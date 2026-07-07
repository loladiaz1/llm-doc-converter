import pytest

from llmdoc.core import Block, BlockType, Document, Heading, Image, Page, Paragraph, Table


def test_paragraph_str_and_type():
    p = Paragraph(page_number=1, content="Hola mundo")
    assert str(p) == "Hola mundo"
    assert p.block_type == BlockType.TEXT


def test_heading_default_level():
    h = Heading(page_number=1, content="Título")
    assert h.level == 1
    assert h.block_type == BlockType.HEADING


def test_table_str_representation():
    t = Table(
        page_number=1,
        headers=["Cliente", "País", "Riesgo"],
        rows=[["John", "USA", "Alto"]],
    )
    assert t.block_type == BlockType.TABLE
    assert "1 filas x 3 columnas" in str(t)


def test_image_without_description():
    img = Image(page_number=1, image_path="/tmp/foo.png")
    assert str(img) == "[imagen]"
    assert img.block_type == BlockType.IMAGE


def test_block_cannot_be_instantiated_directly():
    with pytest.raises(TypeError):
        Block(page_number=1)  # type: ignore[abstract]


def test_page_blocks_by_type():
    page = Page(page_number=1)
    page.add_block(Heading(page_number=1, content="H1"))
    page.add_block(Paragraph(page_number=1, content="Texto"))

    headings = page.blocks_by_type(BlockType.HEADING)
    assert len(headings) == 1
    assert isinstance(headings[0], Heading)


def test_document_all_blocks_across_pages():
    doc = Document(metadata={"title": "Test"})

    page1 = Page(page_number=1)
    page1.add_block(Paragraph(page_number=1, content="Bloque 1"))

    page2 = Page(page_number=2)
    page2.add_block(Table(page_number=2, headers=["A"], rows=[["1"]]))

    doc.add_page(page1)
    doc.add_page(page2)

    all_blocks = list(doc.all_blocks())
    assert len(all_blocks) == 2
    assert isinstance(all_blocks[1], Table)
