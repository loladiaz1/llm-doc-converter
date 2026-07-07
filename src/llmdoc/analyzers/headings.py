"""Heading analysis helpers."""


def analyze_headings(blocks):
    return [block for block in blocks if getattr(block, "kind", None) == "heading"]
