# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
"""Independent acceptance checks for the fictional shop. No model or network."""

import hashlib
import json
import sys


def canonical(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"),
                      sort_keys=True, allow_nan=False).encode("utf-8")


def audit(request):
    artifact = request["artifact"]
    digest = hashlib.sha256(canonical(artifact)).hexdigest()
    chunk = request["chunk"]
    pt = chunk["model"] in ("geral", "código")

    def result(verdict, portuguese, english):
        return {"sha256": digest, "verdict": verdict,
                "reason": portuguese if pt else english}

    if digest != request["sha256"]:
        return result("block", "A entrega mudou desde o registro.",
                      "The artifact changed after it was recorded.")

    # Compare with the shop's approved examples, independently of the worker.
    message = ("Frete grátis a partir de R$ 500, inclusive." if pt else
               "Free delivery from $500 inclusive.")
    cases = [49999, 50000, 50001]
    expected = {
        "A": {"threshold": 50000, "fee": 1500, "cases": cases},
        "B": {"cases": cases, "fees": [1500, 0, 0]},
        "C": {"threshold": 50000, "message": message},
        "D": {"totals": [51499, 50000, 50001], "message": message, "consistent": True},
    }

    code = chunk["id"]
    if code not in expected:
        return result("block", "Não há um teste para essa tarefa.",
                      "No acceptance test exists for this task.")
    required = {"A": [], "B": ["A"], "C": ["A"], "D": ["B", "C"]}
    parents = {key: expected[key] for key in required[code]}
    if canonical(request["dependencies"]) != canonical(parents):
        return result("block", "Confira as entregas das tarefas anteriores.",
                      "Review the upstream artifacts.")

    if canonical(artifact) == canonical(expected[code]):
        return result("approve", "A entrega confere com o exemplo da loja.",
                      "The artifact matches the shop's example.")
    if code == "B" and artifact == {"cases": cases, "fees": [1500, 1500, 0]}:
        return result("reject", "Para 50000 centavos, o frete foi 1500. Esperado 0.",
                      "At 50000 cents the fee was 1500. Expected 0.")
    return result("reject", "A entrega diverge do exemplo aprovado pela loja.",
                  "The artifact differs from the approved example.")


if __name__ == "__main__":
    request = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    print(json.dumps(audit(request), ensure_ascii=True))
