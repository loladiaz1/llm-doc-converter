"""List analysis helpers."""


def analyze_lists(blocks):
    return [block for block in blocks if getattr(block, "kind", None) == "list"]
