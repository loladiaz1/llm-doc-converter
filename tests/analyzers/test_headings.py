from llmdoc.analyzers.headings import HeadingAnalyzer
from llmdoc.core.document import Document
from llmdoc.core.heading import Heading
from llmdoc.core.page import Page
from llmdoc.core.paragraph import Paragraph


def _build_document(sizes_per_block: list[float]) -> Document:
    """Arma un Document con un Paragraph por cada tamaño de fuente dado."""
    page = Page(page_number=1)
    for i, size in enumerate(sizes_per_block):
        page.add_block(Paragraph(page_number=1, content=f"Bloque {i}", font_size=size))

    document = Document()
    document.add_page(page)
    return document


def test_paragraph_above_threshold_becomes_heading():
    # Promedio = (10+10+10+24)/4 = 13.5; threshold default (x1.15) = 15.525
    document = _build_document([10, 10, 10, 24])

    result = HeadingAnalyzer().analyze(document)
    blocks = result.pages[0].blocks

    headings = [b for b in blocks if isinstance(b, Heading)]
    paragraphs = [b for b in blocks if isinstance(b, Paragraph)]

    assert len(headings) == 1
    assert headings[0].content == "Bloque 3"
    assert headings[0].level == 1
    assert len(paragraphs) == 3


def test_document_with_uniform_font_size_has_no_headings():
    document = _build_document([12, 12, 12, 12])

    result = HeadingAnalyzer().analyze(document)
    headings = [b for b in result.pages[0].blocks if isinstance(b, Heading)]

    assert len(headings) == 0


def test_single_paragraph_document_never_becomes_heading():
    document = _build_document([30])

    result = HeadingAnalyzer().analyze(document)
    headings = [b for b in result.pages[0].blocks if isinstance(b, Heading)]

    assert len(headings) == 0


def test_document_without_font_size_is_left_untouched():
    page = Page(page_number=1)
    page.add_block(Paragraph(page_number=1, content="Sin fuente", font_size=None))
    document = Document()
    document.add_page(page)

    result = HeadingAnalyzer().analyze(document)
    blocks = result.pages[0].blocks

    assert len(blocks) == 1
    assert isinstance(blocks[0], Paragraph)


def test_custom_threshold_ratio():
    # Promedio = 12; con threshold_ratio=1.5, threshold=18 -> 20 sí es heading, con default 1.15 (13.8) también lo sería igual
    document = _build_document([10, 12, 14, 20])

    result = HeadingAnalyzer(threshold_ratio=1.5).analyze(document)
    headings = [b for b in result.pages[0].blocks if isinstance(b, Heading)]

    assert len(headings) == 1
    assert headings[0].content == "Bloque 3"
