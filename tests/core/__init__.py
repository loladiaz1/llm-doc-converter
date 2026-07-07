from llmdoc.core.block import Block, BlockType
from llmdoc.core.document import Document
from llmdoc.core.page import Page


def test_block_str_returns_content():
    block = Block(content="Hola mundo", block_type=BlockType.TEXT, page_number=1)
    assert str(block) == "Hola mundo"


def test_page_add_block_and_str():
    page = Page(page_number=1)
    page.add_block(Block("Título", BlockType.HEADING, page_number=1))
    page.add_block(Block("Contenido", BlockType.TEXT, page_number=1))

    assert len(page.blocks) == 2
    assert str(page) == "Título\nContenido"


def test_page_blocks_by_type():
    page = Page(page_number=1)
    page.add_block(Block("H1", BlockType.HEADING, page_number=1))
    page.add_block(Block("Texto", BlockType.TEXT, page_number=1))

    headings = page.blocks_by_type(BlockType.HEADING)
    assert len(headings) == 1
    assert headings[0].content == "H1"


def test_document_total_pages_and_all_blocks():
    doc = Document(metadata={"title": "Test Doc"})

    page1 = Page(page_number=1)
    page1.add_block(Block("Bloque 1", BlockType.TEXT, page_number=1))

    page2 = Page(page_number=2)
    page2.add_block(Block("Bloque 2", BlockType.TEXT, page_number=2))

    doc.add_page(page1)
    doc.add_page(page2)

    assert doc.total_pages == 2
    assert doc.metadata["title"] == "Test Doc"

    all_blocks = list(doc.all_blocks())
    assert len(all_blocks) == 2
    assert all_blocks[0].content == "Bloque 1"
    assert all_blocks[1].content == "Bloque 2"
