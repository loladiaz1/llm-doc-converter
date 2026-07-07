"""Page model."""

from dataclasses import dataclass, field


@dataclass
class Page:
    number: int = 0
    blocks: list = field(default_factory=list)
