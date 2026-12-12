# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
"""Offline worker for the two example matrices. All amounts are integer cents."""

import json
import sys


def notice(threshold, pt):
    amount = threshold // 100
    if pt:
        return f"Frete grátis a partir de R$ {amount}, inclusive."
    return f"Free delivery from ${amount} inclusive."


def execute(request):
    chunk = request["chunk"]
    code, inputs = chunk["id"], request["dependencies"]
    pt = chunk["model"] in ("geral", "código")

    if code == "A":
        return {"threshold": 50000, "fee": 1500, "cases": [49999, 50000, 50001]}

    if code == "B":
        rule = inputs["A"]
        # Deliberate regression on the first try. Equality should qualify.
        fees = []
        for amount in rule["cases"]:
            if request["attempt"] == 1:
                free = amount > rule["threshold"]
            else:
                free = amount >= rule["threshold"]
            fees.append(0 if free else rule["fee"])
        return {"cases": rule["cases"], "fees": fees}

    if code == "C":
        limit = inputs["A"]["threshold"]
        return {"threshold": limit, "message": notice(limit, pt)}

    if code == "D":
        prices, banner = inputs["B"], inputs["C"]
        cases, fees = prices["cases"], prices["fees"]
        if len(cases) != 3 or len(fees) != 3:
            raise ValueError("Expected three boundary cases and three fees")
        limit = banner["threshold"]
        matches = banner["message"] == notice(limit, pt) and all(
            (fee == 0) == (amount >= limit) for amount, fee in zip(cases, fees)
        )
        return {
            "totals": [amount + fee for amount, fee in zip(cases, fees)],
            "message": banner["message"],
            "consistent": matches,
        }

    raise ValueError("Demo workers only support the supplied A–D exercise")


if __name__ == "__main__":
    request = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    print(json.dumps({"artifact": execute(request)}, ensure_ascii=True))
