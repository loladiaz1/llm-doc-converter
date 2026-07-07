"""Document model."""

from dataclasses import dataclass, field


@dataclass
class Document:
    title: str = ""
    pages: list = field(default_factory=list)
    metadata: dict = field(default_factory=dict)
