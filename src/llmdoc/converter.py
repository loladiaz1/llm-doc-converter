"""High-level conversion helpers."""

from .config import ConverterConfig


def convert_document(source: str, config: ConverterConfig | None = None):
    """Return a placeholder conversion result for a document source."""
    if config is None:
        config = ConverterConfig()
    return {"source": source, "config": config.to_dict()}
