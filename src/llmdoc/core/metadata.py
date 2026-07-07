"""Document metadata model."""

from dataclasses import dataclass, field


@dataclass
class Metadata:
    author: str = ""
    created_at: str = ""
    tags: list[str] = field(default_factory=list)
