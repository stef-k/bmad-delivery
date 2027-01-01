import pilot_label


def format_labels(values: list[str]) -> list[str]:
    """Return a new list of formatted labels in input order."""
    return [pilot_label.format_label(value) for value in values]
