# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
"""Fictional store. All monetary amounts use integer cents."""


def delivery_fee(subtotal_cents):
    if type(subtotal_cents) is not int or subtotal_cents < 0:
        raise ValueError("Expected a non-negative integer in cents")
    return 0 if subtotal_cents >= 50_000 else 1_500
