# Originally created by WeaveCode · Copyright © 2026 WeaveCode · https://weavecode.co.uk · SUL-1.0
"""Synthetic calendar rule in minutes after midnight."""


def fits(start, duration, deadline):
    if not all(type(value) is int for value in (start, duration, deadline)):
        raise ValueError("integer minutes required")
    if not (0 <= start < 1440 and 0 < duration <= 1440 and 0 < deadline <= 1440):
        raise ValueError("invalid minute range")
    return start + duration < deadline
