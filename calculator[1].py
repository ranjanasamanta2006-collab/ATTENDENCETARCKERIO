"""Attendance maths. Integer arithmetic avoids rounding errors."""


def percentage(attended, total):
    return attended * 100 / total if total else 0.0


def can_skip(attended, total, required):
    """Classes you can miss in a row and stay at or above `required` percent."""
    return max(0, attended * 100 // required - total)


def need_to_attend(attended, total, required):
    """Classes to attend in a row to reach `required` percent (None if impossible)."""
    short = required * total - 100 * attended
    if short <= 0:
        return 0
    if required == 100:
        return None
    return -(-short // (100 - required))  # round up
