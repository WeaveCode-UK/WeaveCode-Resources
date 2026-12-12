# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
"""Run an approved dependency graph without an LLM in the control loop. Python 3.9+."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from check_matrix import unique_keys, validate

HERE = Path(__file__).resolve().parent
# Only the concurrency limit may vary in the built-in delivery example.
EXAMPLES = {
    "267242671f5f2ee29ad4cfe9f89ef436db5b62f63f539a904d9a973a8fc72873": "pt-BR",
    "c00a96fe10f4639d96a900045518a6cf35532792a43a95e35364479abfc9c5f5": "en",
}
MAX_ATTEMPTS = 3


def encode(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def digest(value):
    return hashlib.sha256(encode(value)).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)


def atomic(path, text):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, mode="w",
                                     encoding="utf-8") as f:
        tmp = Path(f.name)
        try:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        except BaseException:
            f.close()
            tmp.unlink(missing_ok=True)
            raise
    try:
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


@contextmanager
def exclusive(folder):
    folder.mkdir(parents=True, exist_ok=True)
    lock = folder / "run.lock"
    try:
        handle = lock.open("x", encoding="utf-8")
    except FileExistsError:
        raise ValueError("run.lock exists. Check for another runner before recovery.") from None
    try:
        with handle:
            handle.write(str(os.getpid()) + "\n")
        if not (folder / "state.json").exists():
            if any(p.name not in {"run.lock", "PAUSE"} for p in folder.iterdir()):
                raise ValueError("Choose an empty run directory or one with its own state.json")
        yield
    finally:
        lock.unlink(missing_ok=True)


def invoke(path, data, timeout):
    """Each adapter gets a new process. No command is read from the matrix."""
    with tempfile.TemporaryDirectory() as work:
        proc = subprocess.run([sys.executable, "-B", "-X", "utf8", str(path)],
                              input=encode(data), stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL, timeout=timeout, cwd=work)
    if proc.returncode:
        raise ValueError(f"{path.name} exited with code {proc.returncode}")
    if len(proc.stdout) > 262144:
        raise ValueError("adapter response exceeds 256 KiB")
    try:
        value = json.loads(proc.stdout.decode("utf-8"), object_pairs_hook=unique_keys)
        encode(value)
    except (ValueError, RecursionError):
        raise ValueError("adapter must return one valid UTF-8 JSON object") from None
    if not isinstance(value, dict):
        raise ValueError("expected JSON object")
    return value


def validate_response(stage, result, request):
    if stage == "execute":
        if set(result) != {"artifact"} or not isinstance(result["artifact"], dict):
            raise ValueError("expected an artifact object")
        return
    if set(result) != {"sha256", "verdict", "reason"}:
        raise ValueError("expected sha256, verdict and reason")
    if result["sha256"] != request["sha256"]:
        raise ValueError("review hash mismatch / revisão de outra entrega")
    if result["verdict"] not in ("approve", "reject", "block"):
        raise ValueError("unknown verdict")
    why = result["reason"]
    if not isinstance(why, str) or not why.strip() or len(why) > 2000:
        raise ValueError("review reason must contain 1 to 2000 characters")


class Pipeline:
    def __init__(self, args):
        matrix = read_json(args.matrix)
        validate(matrix)
        self.rows = {r["id"]: r for r in matrix["chunks"]}
        self.cap = min(matrix["parallelism"], 16)
        self.args = args
        self.folder = args.run
        lang = EXAMPLES.get(digest(matrix["chunks"]))
        self.pt = lang == "pt-BR" or args.matrix.parent.name == "pt-BR"
        if (args.executor is None) != (args.auditor is None):
            raise ValueError("Supply --executor and --auditor together")
        if args.executor is None and not lang:
            raise ValueError("Custom tasks need --executor and --auditor. See ADAPTERS.md")
        self.adapters = {
            "execute": (args.executor or HERE / "demo_executor.py").resolve(strict=True),
            "review": (args.auditor or HERE / "demo_auditor.py").resolve(strict=True),
        }
        if any(p.suffix != ".py" or not p.is_file() for p in self.adapters.values()):
            raise ValueError("Use local Python adapter files (.py)")
        if self.adapters["execute"].samefile(self.adapters["review"]):
            raise ValueError("Choose distinct executor and auditor files")
        self.identity = {"format": 1, "matrix": digest(matrix), "adapters": self.hashes()}

    def hashes(self):
        return {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in self.adapters.items()}

    def load(self):
        path = self.folder / "state.json"
        if path.exists():
            self.state = read_json(path)
            if not isinstance(self.state, dict) or self.state.pop("checksum", None) != digest(self.state):
                raise ValueError("Invalid state checksum. Restore a trusted checkpoint.")
            if self.state["identity"] != self.identity:
                raise ValueError("Matrix or adapter changed. Use a new --run directory.")
        else:
            self.state = {"identity": self.identity, "events": [], "tasks": {
                k: {"status": "pending", "attempt": 0, "rejections": 0, "artifact": None,
                    "sha256": None, "history": [], "note": "", "reason": ""}
                for k in self.rows}}
        self.tasks = self.state["tasks"]
        for key, task in self.tasks.items():
            if task["status"] == "executing":
                self.block(key, "execute", "Interrupted / execução interrompida. Check side effects.")
        self.save()

    def event(self, key, message):
        stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
        self.state["events"].append(f"{stamp} {key} {message}")

    def save(self):
        snapshot = {**self.state, "checksum": digest(self.state)}
        atomic(self.folder / "state.json", json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n")
        lines = ["# Esteira / Pipeline", "", "| ID | Estado / Status | Tentativa / Attempt | SHA-256 |",
                 "| --- | --- | --- | --- |"]
        held = []
        for k, t in self.tasks.items():
            lines.append(f"| {k} | {t['status']} | {t['attempt']} | {(t['sha256'] or '-')[:12]} |")
            if t["status"] == "blocked":
                held.append(k)
        lines += ["", "## Precisa do responsável / Needs a decision", "",
                  ", ".join(held) or "—", "", "## Histórico / History", ""]
        # Render adapter messages as plain text, never as live Markdown.
        lines += ["    " + " ".join(msg.split()) for msg in self.state["events"]]
        atomic(self.folder / "status.md", "\n".join(lines) + "\n")

    def block(self, key, stage, reason):
        t = self.tasks[key]
        t.update(status="blocked", resume=stage, reason=reason)
        self.event(key, f"BLOCKED ({stage}) {reason}")

    def retry(self, key, note):
        if key not in self.tasks or self.tasks[key]["status"] != "blocked" or not note.strip():
            raise ValueError("Retry requires a blocked ID and a non-empty --note")
        t = self.tasks[key]
        stage = t.pop("resume")
        t.update(status="review" if stage == "review" else "pending", note=note,
                 rejections=0, reason="")
        self.event(key, "RETRY " + note)
        self.save()

    def request(self, key, stage):
        row, t = self.rows[key], self.tasks[key]
        inputs = {dep: self.tasks[dep]["artifact"] for dep in row["after"]}
        request = {"chunk": row, "attempt": t["attempt"], "dependencies": inputs,
                   "previous": t["history"][-1] if t["history"] else None, "note": t["note"]}
        if stage == "review":
            request.update(artifact=t["artifact"], sha256=t["sha256"])
        return request

    def accept_response(self, key, stage, result):
        t = self.tasks[key]
        if stage == "execute":
            artifact = result["artifact"]
            t.update(artifact=artifact, sha256=digest(artifact), status="review")
            self.event(key, f"REVIEW {t['sha256'][:12]}")
            return

        decision = result["verdict"]
        t["history"].append({"attempt": t["attempt"], "artifact": t["artifact"], **result})
        t["reason"] = result["reason"]
        self.event(key, f"{decision.upper()} {t['reason']}")
        if decision == "approve":
            t["status"] = "approved"
        elif decision == "block":
            self.block(key, "review", t["reason"])
        else:
            t["rejections"] += 1
            if t["rejections"] >= MAX_ATTEMPTS:
                self.block(key, "execute", "3 rejections / 3 reprovações")
            else:
                t["status"] = "pending"

    def process(self, keys, stage):
        if not keys:
            return
        if self.hashes() != self.identity["adapters"]:
            raise ValueError("Adapter changed during the run")
        if stage == "execute":
            for k in keys:
                t = self.tasks[k]
                t.update(status="executing", attempt=t["attempt"] + 1, artifact=None, sha256=None)
                self.event(k, f"EXECUTE #{t['attempt']}")
            # Persist the reservation before starting any adapter with possible side effects.
            self.save()
        requests = {k: self.request(k, stage) for k in keys}
        with ThreadPoolExecutor(max_workers=len(keys)) as pool:
            running = {pool.submit(invoke, self.adapters[stage], req, self.args.timeout): k
                       for k, req in requests.items()}
            # Only the control loop mutates the state, even when workers overlap.
            for job in as_completed(running):
                key = running[job]
                try:
                    result = job.result()
                    validate_response(stage, result, requests[key])
                    self.accept_response(key, stage, result)
                except (OSError, ValueError, RecursionError, subprocess.SubprocessError) as err:
                    self.block(key, stage, str(err))
                self.save()

    def run(self):
        self.load()
        if self.args.retry:
            self.retry(self.args.retry, self.args.note)
        while not (self.folder / "PAUSE").exists():
            review = [k for k, t in self.tasks.items() if t["status"] == "review"]
            ready = [k for k, t in self.tasks.items()
                     if t["status"] == "pending" and
                     all(self.tasks[d]["status"] == "approved" for d in self.rows[k]["after"])]
            batch = (review + ready)[:self.cap]
            if not batch:
                break
            self.event("+".join(batch), "ROUND / RODADA")
            print(("Rodada" if self.pt else "Round") + "  " + " + ".join(batch), flush=True)
            self.process([k for k in batch if k in ready], "execute")
            self.process([k for k in batch if self.tasks[k]["status"] == "review"], "review")
            for k in batch:
                t = self.tasks[k]
                if t["status"] == "pending":
                    outcome = "refazer" if self.pt else "retry"
                elif t["status"] == "approved":
                    outcome = "aprovado" if self.pt else "approved"
                else:
                    outcome = "bloqueado" if self.pt else "blocked"
                print(f"  {k} #{t['attempt']}  {outcome}")
            if self.args.once:
                break
        blocked = any(t["status"] == "blocked" for t in self.tasks.values())
        if blocked:
            print("Precisa do responsável / Decision needed")
        elif all(t["status"] == "approved" for t in self.tasks.values()):
            print("Concluída / Complete")
        elif (self.folder / "PAUSE").exists():
            print("Pausada / Paused")
        print(self.folder / "status.md")
        return int(blocked)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("matrix", type=Path)
    p.add_argument("--run", required=True, type=Path, help="Dedicated local checkpoint folder")
    p.add_argument("--once", action="store_true", help="Run one batch only")
    p.add_argument("--executor", type=Path, help="Trusted Python worker")
    p.add_argument("--auditor", type=Path, help="Trusted independent reviewer")
    p.add_argument("--timeout", type=int, default=60, help="Seconds per adapter call")
    p.add_argument("--retry", metavar="ID", help="Reopen a blocked step after investigation")
    p.add_argument("--note", default="", help="Decision or remediation for --retry")
    args = p.parse_args()
    if not 1 <= args.timeout <= 86400:
        p.error("Use a timeout of 1 to 86400 seconds")
    if bool(args.retry) != bool(args.note.strip()):
        p.error("Use --retry ID with --note TEXT")
    try:
        pipeline = Pipeline(args)
        with exclusive(args.run):
            return pipeline.run()
    except (ValueError, OSError, KeyError, TypeError, RecursionError) as err:
        print(f"ERROR: {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
