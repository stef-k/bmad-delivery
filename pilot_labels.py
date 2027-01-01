import pilot_label


def format_labels(values: list[str]) -> list[str]:
    """Return a new list of formatted labels in input order."""
    return [pilot_label.format_label(value) for value in values]


def count_nonempty_labels(values: list[str]) -> int:
    """Count entries whose formatted labels are nonempty, including repeats."""
    return sum(1 for value in values if pilot_label.format_label(value))


def has_nonempty_labels(values: list[str]) -> bool:
    """Return whether any formatted label is nonempty."""
    return count_nonempty_labels(values) > 0
