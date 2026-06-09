from pathlib import Path

import pytest

from file_to_markdown.converters.html import HtmlConverter
from file_to_markdown.errors import ConversionError

FIXTURES = Path(__file__).parent / "fixtures"


def test_convert_sample_html_preserves_headings() -> None:
    markdown = HtmlConverter().convert(FIXTURES / "sample.html")

    assert "# Título principal" in markdown
    assert "## Subsección" in markdown


def test_convert_html_renders_inline_and_lists(tmp_path: Path) -> None:
    html_path = tmp_path / "doc.html"
    html_path.write_text(
        "<h1>T</h1><p>Un <strong>fuerte</strong>.</p><ul><li>uno</li><li>dos</li></ul>",
        encoding="utf-8",
    )

    markdown = HtmlConverter().convert(html_path)

    assert "# T" in markdown
    assert "**fuerte**" in markdown
    assert "uno" in markdown and "dos" in markdown


def test_empty_file_raises_conversion_error(tmp_path: Path) -> None:
    empty = tmp_path / "empty.html"
    empty.write_text("", encoding="utf-8")

    with pytest.raises(ConversionError):
        HtmlConverter().convert(empty)


def test_blank_html_raises_conversion_error(tmp_path: Path) -> None:
    blank = tmp_path / "blank.html"
    blank.write_text("   \n  ", encoding="utf-8")

    with pytest.raises(ConversionError):
        HtmlConverter().convert(blank)
