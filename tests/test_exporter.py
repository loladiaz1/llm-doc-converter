from llmdoc.exporters.markdown import MarkdownExporter


def test_exporter_placeholder():
    exporter = MarkdownExporter()
    assert exporter is not None
