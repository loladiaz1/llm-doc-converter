"""Table analysis helpers."""


def analyze_tables(blocks):
    return [block for block in blocks if getattr(block, "kind", None) == "table"]
