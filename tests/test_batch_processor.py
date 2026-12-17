from src.batch_processor import BatchProcessor


def test_batch_processing(tmp_path):

    input_dir = tmp_path / "input"
    output_dir = tmp_path / "output"

    input_dir.mkdir()

    (input_dir / "one.md").write_text("# One", encoding="utf-8")
    (input_dir / "two.md").write_text("# Two", encoding="utf-8")
    (input_dir / "ignored.txt").write_text("Ignore", encoding="utf-8")

    processor = BatchProcessor()

    result = processor.process_folder(
        str(input_dir),
        str(output_dir),
    )

    assert result["total"] == 2
    assert len(result["successful"]) == 2
    assert len(result["failed"]) == 0


def test_recursive_batch_processing(tmp_path):

    input_dir = tmp_path / "input"
    nested_dir = input_dir / "chapters"

    nested_dir.mkdir(parents=True)

    (input_dir / "one.md").write_text("# One", encoding="utf-8")
    (nested_dir / "two.md").write_text("# Two", encoding="utf-8")

    processor = BatchProcessor()

    result = processor.process_folder(
        str(input_dir),
        str(tmp_path / "output"),
        recursive=True,
    )

    assert result["total"] == 2
    assert len(result["successful"]) == 2


def test_batch_continues_after_conversion_failure(tmp_path, monkeypatch):

    input_dir = tmp_path / "input"
    input_dir.mkdir()

    (input_dir / "good.md").write_text("# Good", encoding="utf-8")
    (input_dir / "bad.md").write_text("# Bad", encoding="utf-8")

    processor = BatchProcessor()

    original_convert = processor.converter.convert_file

    def simulate_failure(input_file, *args, **kwargs):

        if input_file.endswith("bad.md"):
            raise RuntimeError("Simulated conversion failure")

        return original_convert(input_file, *args, **kwargs)

    monkeypatch.setattr(
        processor.converter,
        "convert_file",
        simulate_failure,
    )

    result = processor.process_folder(
        str(input_dir),
        str(tmp_path / "output"),
    )

    assert result["total"] == 2
    assert len(result["successful"]) == 1
    assert len(result["failed"]) == 1
    assert "Simulated conversion failure" in result["failed"][0]["error"]
