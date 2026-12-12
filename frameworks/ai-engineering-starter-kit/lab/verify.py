# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
"""Check the local teaching example with the old or requested business rule."""

from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("baseline", "request", "solution"))
    mode = parser.parse_args().mode
    path = Path(__file__).resolve().parent
    code = path / ("solution/quote.py" if mode == "solution" else "quote.py")
    delivery_fee = run_path(str(code))["delivery_fee"]
    expected_at_threshold = 1500 if mode == "baseline" else 0
    cases = [
        (0, 1500), (49_999, 1500), (50_000, expected_at_threshold),
        (50_001, 0), (200_000, 0), (-1, "ValueError"), (True, "ValueError"),
        (500.0, "ValueError"), ("50000", "ValueError"),
    ]
    passed = 0
    for subtotal, expected in cases:
        try:
            actual = delivery_fee(subtotal)
        except ValueError:
            actual = "ValueError"
        ok = type(expected) is type(actual) and expected == actual
        passed += int(ok)
        print(f"{'OK' if ok else 'FAIL'}  {subtotal!r} -> {actual!r}  [expected {expected!r}]")
    print(f"{mode}: {passed}/{len(cases)}")
    return int(passed != len(cases))


if __name__ == "__main__":
    raise SystemExit(main())
