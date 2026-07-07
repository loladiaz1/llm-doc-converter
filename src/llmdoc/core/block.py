"""Base block model."""

from dataclasses import dataclass


@dataclass
class Block:
    kind: str = "text"
    text: str = ""
