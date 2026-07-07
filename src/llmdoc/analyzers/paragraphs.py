"""Paragraph analysis helpers."""


def analyze_paragraphs(blocks):
    return [block for block in blocks if getattr(block, "kind", None) == "paragraph"]
