"""String helpers."""


def normalize_whitespace(value: str) -> str:
    return " ".join(value.split())
