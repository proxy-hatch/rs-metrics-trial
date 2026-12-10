"""Sentences for the report page."""


def volume_line(level: str) -> str:
    """The sentence for the volume request parameter: quiet, normal or loud."""
    if level == "loud":
        return "The report prints every row."
    if level == "quiet":
        return "The report prints the totals only."
    return "The report prints the rows that changed."
