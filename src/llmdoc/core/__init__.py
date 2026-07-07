"""Modelos internos del documento: Document, Page y las variantes de Block."""

from llmdoc.core.block import Block, BlockType
from llmdoc.core.document import Document
from llmdoc.core.heading import Heading
from llmdoc.core.image import Image
from llmdoc.core.page import Page
from llmdoc.core.paragraph import Paragraph
from llmdoc.core.table import Table

__all__ = [
    "Block",
    "BlockType",
    "Document",
    "Heading",
    "Image",
    "Page",
    "Paragraph",
    "Table",
]
