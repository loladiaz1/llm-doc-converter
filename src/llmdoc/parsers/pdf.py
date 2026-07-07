"""PDF parser placeholder."""

from .base import BaseParser


class PDFParser(BaseParser):
    def parse(self, source: str):
        return {"source": source, "kind": "pdf"}
