"""Configuration options for conversion."""

from dataclasses import dataclass, asdict


@dataclass
class ConverterConfig:
    output_format: str = "markdown"
    preserve_metadata: bool = True

    def to_dict(self) -> dict:
        return asdict(self)
