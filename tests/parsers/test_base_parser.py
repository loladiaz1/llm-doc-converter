from pathlib import Path
from typing import Tuple

import pytest

from llmdoc.core.document import Document
from llmdoc.parsers.base import BaseParser


class DummyParser(BaseParser):
    """Implementación mínima solo para probar el contrato de BaseParser."""

    @property
    def supported_extensions(self) -> Tuple[str, ...]:
        return (".dummy",)

    def parse(self, file_path):
        return Document(metadata={"source_file": Path(file_path).name})


def test_base_parser_cannot_be_instantiated_directly():
    with pytest.raises(TypeError):
        BaseParser()  # type: ignore[abstract]


def test_supports_matches_extension():
    parser = DummyParser()
    assert parser.supports("archivo.dummy") is True
    assert parser.supports("archivo.pdf") is False


def test_supports_is_case_insensitive():
    parser = DummyParser()
    assert parser.supports("ARCHIVO.DUMMY") is True


def test_parse_returns_document():
    parser = DummyParser()
    doc = parser.parse("algo.dummy")
    assert isinstance(doc, Document)
    assert doc.metadata["source_file"] == "algo.dummy"
