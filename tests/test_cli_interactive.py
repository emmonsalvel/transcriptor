from pathlib import Path

from file_to_markdown.cli import _parse_selection, main


def test_parse_selection_single() -> None:
    assert _parse_selection("2", 3) == [1]


def test_parse_selection_multiple_comma_and_space() -> None:
    assert _parse_selection("1,3", 3) == [0, 2]
    assert _parse_selection("3 1", 3) == [2, 0]


def test_parse_selection_all_keywords() -> None:
    assert _parse_selection("a", 3) == [0, 1, 2]
    assert _parse_selection("todos", 3) == [0, 1, 2]


def test_parse_selection_deduplicates() -> None:
    assert _parse_selection("2,2,2", 3) == [1]


def test_parse_selection_rejects_out_of_range() -> None:
    assert _parse_selection("0", 3) is None
    assert _parse_selection("4", 3) is None


def test_parse_selection_rejects_non_numeric() -> None:
    assert _parse_selection("x", 3) is None
    assert _parse_selection("", 3) is None


def test_interactive_converts_chosen_file(tmp_path: Path, monkeypatch) -> None:
    src = tmp_path / "input"
    src.mkdir()
    (src / "a.csv").write_text("x,y\n1,2\n", encoding="utf-8")
    (src / "b.csv").write_text("p,q\n3,4\n", encoding="utf-8")
    out = tmp_path / "output"

    monkeypatch.setattr("builtins.input", lambda _prompt="": "1")

    code = main(["-i", str(src), "-o", str(out)])

    assert code == 0
    produced = sorted(p.name for p in out.glob("*.md"))
    assert produced == ["a.md"]


def test_interactive_quit_cancels(tmp_path: Path, monkeypatch) -> None:
    src = tmp_path / "input"
    src.mkdir()
    (src / "a.csv").write_text("x,y\n1,2\n", encoding="utf-8")
    out = tmp_path / "output"

    monkeypatch.setattr("builtins.input", lambda _prompt="": "q")

    code = main(["-i", str(src), "-o", str(out)])

    assert code == 1
    assert not out.exists()
