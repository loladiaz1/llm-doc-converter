from llmdoc.parsers.pdf import PDFParser


def test_pdf_parser_placeholder():
    parser = PDFParser()
    assert parser is not None
