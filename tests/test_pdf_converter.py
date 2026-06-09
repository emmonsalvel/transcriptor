from pathlib import Path

import pytest

from file_to_markdown.converters.pdf import PdfConverter
from file_to_markdown.errors import ConversionError

FIXTURES = Path(__file__).parent / "fixtures"


def test_convert_pdf_extracts_text_per_page() -> None:
    markdown = PdfConverter().convert(FIXTURES / "sample.pdf")

    assert "## Página 1" in markdown
    assert "Informe de ejemplo" in markdown
    assert "Primera linea de contenido." in markdown
    assert "## Página 2" in markdown
    assert "Segunda pagina con mas texto." in markdown


def test_empty_file_raises_conversion_error(tmp_path: Path) -> None:
    empty = tmp_path / "empty.pdf"
    empty.write_bytes(b"")

    with pytest.raises(ConversionError):
        PdfConverter().convert(empty)


def test_corrupt_pdf_raises_conversion_error(tmp_path: Path) -> None:
    corrupt = tmp_path / "corrupt.pdf"
    corrupt.write_text("esto no es un PDF válido", encoding="utf-8")

    with pytest.raises(ConversionError):
        PdfConverter().convert(corrupt)
