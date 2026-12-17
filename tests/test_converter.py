from pathlib import Path

import pytest

from src.converter import DocumentConverter


def test_successful_markdown_conversion(tmp_path):

    input_dir = tmp_path / "input"
    output_dir = tmp_path / "output"

    input_dir.mkdir()

    source = input_dir / "sample.md"
    source.write_text("# Hello Testing", encoding="utf-8")

    converter = DocumentConverter()

    result = converter.convert_file(
        str(source),
        str(output_dir),
    )

    assert result.exists()
    assert result.name == "sample.md"
    assert "# Hello Testing" in result.read_text(encoding="utf-8")


def test_missing_file(tmp_path):

    converter = DocumentConverter()

    with pytest.raises(FileNotFoundError):
        converter.convert_file(str(tmp_path / "missing.pdf"))


def test_unsupported_extension(tmp_path):

    source = tmp_path / "sample.txt"
    source.write_text("Test", encoding="utf-8")

    converter = DocumentConverter()

    with pytest.raises(ValueError, match="Unsupported file type"):
        converter.convert_file(str(source))


def test_existing_output_is_not_overwritten(tmp_path):

    source = tmp_path / "sample.md"
    source.write_text("# Original", encoding="utf-8")

    output_dir = tmp_path / "output"
    output_dir.mkdir()

    existing = output_dir / "sample.md"
    existing.write_text("# Existing output", encoding="utf-8")

    converter = DocumentConverter()

    result = converter.convert_file(
        str(source),
        str(output_dir),
    )

    assert result.name == "sample_1.md"
    assert existing.read_text(encoding="utf-8") == "# Existing output"
    assert result.exists()
