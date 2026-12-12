# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
"""Offline integration tests. Run with python3 -B test_orchestrate.py."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parent
EXECUTE = """import json, sys
from pathlib import Path

job = json.load(sys.stdin)
code = job["chunk"]["id"]
assert sorted(job["dependencies"]) == sorted(job["chunk"]["after"])
for parent, result in job["dependencies"].items():
    assert parent == result["id"]
# A repeated dispatch of the same attempt would fail this exclusive create.
Path(__file__).with_name(code + "-" + str(job["attempt"])).touch(exist_ok=False)
print(json.dumps({"artifact": {"id": code}}))
"""
REVIEW = """import json, sys
job = json.load(sys.stdin)
assert job["artifact"]["id"] == job["chunk"]["id"]
print(json.dumps({"sha256": job["sha256"], "verdict": "approve", "reason": "test"}))
"""


class OrchestrationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.run_dir = self.folder / "run"
        self.matrix = ROOT / "pt-BR" / "matrix.json"
        self.adapters = []

    def use_adapters(self, executor=EXECUTE, auditor=REVIEW):
        for role, source in (("executor", executor), ("auditor", auditor)):
            path = self.folder / (role + ".py")
            path.write_text(source, encoding="utf-8")
            self.adapters.extend(["--" + role, str(path)])

    def start(self, *flags, expected=0):
        command = [sys.executable, "-B", str(ROOT / "orchestrate.py"),
                   str(self.matrix), "--run", str(self.run_dir), *self.adapters, *flags]
        result = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=30)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        self.assertTrue((self.run_dir / "status.md").read_text(encoding="utf-8").strip())
        return json.loads((self.run_dir / "state.json").read_text(encoding="utf-8"))["tasks"]

    def check_round(self, tasks, statuses, attempts):
        self.assertEqual([tasks[k]["status"] for k in "ABCD"], statuses.split())
        self.assertEqual([tasks[k]["attempt"] for k in "ABCD"], attempts)

    def test_both_examples(self):
        for lang in ("pt-BR", "en"):
            with self.subTest(language=lang):
                self.run_dir = self.folder / lang
                self.matrix = ROOT / lang / "matrix.json"
                tasks = self.start()
                self.check_round(tasks, "approved approved approved approved", [1, 2, 1, 1])
                self.assertEqual(tasks["B"]["artifact"]["fees"], [1500, 0, 0])
                self.assertEqual(tasks["D"]["artifact"]["totals"], [51499, 50000, 50001])

    def test_pause_rework_and_resume(self):
        first = self.start("--once")
        self.check_round(first, "approved pending pending pending", [1, 0, 0, 0])
        pause = self.run_dir / "PAUSE"
        pause.touch()
        self.check_round(self.start(), "approved pending pending pending", [1, 0, 0, 0])
        pause.unlink()
        second = self.start("--once")
        self.check_round(second, "approved pending approved pending", [1, 1, 1, 0])
        third = self.start("--once")
        self.check_round(third, "approved approved approved pending", [1, 2, 1, 0])
        self.check_round(self.start(), "approved approved approved approved", [1, 2, 1, 1])

    def test_completed_work_is_not_dispatched_again(self):
        self.use_adapters()
        for _ in range(2):
            self.check_round(self.start(), "approved approved approved approved", [1, 1, 1, 1])

    def test_matrix_change_requires_a_new_run(self):
        self.use_adapters()
        data = json.loads(self.matrix.read_text(encoding="utf-8"))
        self.matrix = self.folder / "matrix.json"
        self.matrix.write_text(json.dumps(data), encoding="utf-8")
        self.start("--once")
        data["chunks"][0]["task"] = "Different contract"
        self.matrix.write_text(json.dumps(data), encoding="utf-8")
        self.check_round(self.start(expected=2), "approved pending pending pending", [1, 0, 0, 0])

    def test_three_rejections_require_intervention(self):
        self.use_adapters(auditor=REVIEW.replace('"approve"', '"reject"'))
        self.check_round(self.start(expected=1), "blocked pending pending pending", [3, 0, 0, 0])

    def test_approval_must_match_the_artifact(self):
        self.use_adapters(auditor=REVIEW.replace('job["sha256"]', '"0" * 64'))
        self.check_round(self.start(expected=1), "blocked pending pending pending", [1, 0, 0, 0])

    def test_executor_failure_stops_dependent_work(self):
        self.use_adapters(executor="raise SystemExit(7)\n")
        self.check_round(self.start(expected=1), "blocked pending pending pending", [1, 0, 0, 0])

    def test_reviewer_can_request_a_human(self):
        self.use_adapters(auditor=REVIEW.replace('"approve"', '"block"'))
        self.check_round(self.start(expected=1), "blocked pending pending pending", [1, 0, 0, 0])

    def test_retry_failed_review_reuses_the_same_delivery(self):
        review = REVIEW.replace("print(json.dumps", """
if job["chunk"]["id"] == "A" and job["note"] != "ok":
    raise SystemExit(9)
print(json.dumps""")
        self.use_adapters(auditor=review)
        first = self.start(expected=1)["A"]
        self.assertEqual(first["resume"], "review")
        tasks = self.start("--retry", "A", "--note", "ok")
        self.check_round(tasks, "approved approved approved approved", [1, 1, 1, 1])
        self.assertEqual(tasks["A"]["artifact"], first["artifact"])
        self.assertEqual(tasks["A"]["sha256"], first["sha256"])
        self.assertEqual([p.name for p in self.folder.glob("A-*")], ["A-1"])

    def test_retry_after_three_rejections_keeps_history(self):
        review = REVIEW.replace('"approve"', '"approve" if job["note"] == "ok" else "reject"')
        self.use_adapters(auditor=review)
        blocked = self.start(expected=1)["A"]
        self.assertEqual([r["verdict"] for r in blocked["history"]], ["reject"] * 3)
        tasks = self.start("--retry", "A", "--note", "ok", "--once")
        self.check_round(tasks, "approved pending pending pending", [4, 0, 0, 0])
        history = tasks["A"]["history"]
        self.assertEqual(history[:3], blocked["history"])
        self.assertEqual([r["attempt"] for r in history], [1, 2, 3, 4])
        self.assertEqual(history[-1]["verdict"], "approve")

    def test_modified_checkpoint_is_refused(self):
        self.start("--once")
        path = self.run_dir / "state.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["tasks"]["A"]["artifact"] = {"unexpected": True}
        path.write_text(json.dumps(data), encoding="utf-8")
        before = path.read_bytes()
        self.start(expected=2)
        self.assertEqual(path.read_bytes(), before)

    def test_another_runner_owns_the_lock(self):
        self.start("--once")
        lock = self.run_dir / "run.lock"
        lock.write_bytes(b"123\n")
        self.check_round(self.start(expected=2), "approved pending pending pending", [1, 0, 0, 0])
        self.assertEqual(lock.read_bytes(), b"123\n")

    def test_adapter_change_requires_a_new_run(self):
        self.use_adapters()
        self.start("--once")
        (self.folder / "auditor.py").write_text(REVIEW + "# changed\n", encoding="utf-8")
        self.check_round(self.start(expected=2), "approved pending pending pending", [1, 0, 0, 0])


if __name__ == "__main__":
    unittest.main()
