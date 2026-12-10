"""Tags for items."""


def normalize_tag(tag: str) -> str:
    """`tag` in lower case, without the spaces around it."""
    return tag.strip().lower()
