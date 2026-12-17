import logging
from pathlib import Path

from markitdown import MarkItDown

logger = logging.getLogger(__name__)


class DocumentConverter:

    SUPPORTED_EXTENSIONS = {
        ".pdf",
        ".docx",
        ".xlsx",
        ".pptx",
        ".md",
    }

    def __init__(self):
        self.markitdown = MarkItDown()

    def convert_file(
        self,
        input_file: str,
        output_dir: str = "output",
        relative_path: Path | None = None,
    ) -> Path:

        source = Path(input_file)

        logger.info("Starting conversion: %s", source)

        if not source.exists():
            logger.error("File not found: %s", source)
            raise FileNotFoundError(f"File not found: {source}")

        if not source.is_file():
            logger.error("Not a file: %s", source)
            raise ValueError(f"Not a file: {source}")

        if source.suffix.lower() not in self.SUPPORTED_EXTENSIONS:
            logger.warning("Unsupported file type: %s", source.suffix)
            raise ValueError(f"Unsupported file type: {source.suffix}")

        destination_dir = Path(output_dir)

        if relative_path is not None:
            destination_dir = destination_dir / relative_path.parent

        destination_dir.mkdir(parents=True, exist_ok=True)

        output_file = destination_dir / f"{source.stem}.md"

        counter = 1

        while output_file.exists():
            output_file = destination_dir / f"{source.stem}_{counter}.md"
            counter += 1

        try:

            result = self.markitdown.convert(str(source))

            output_file.write_text(result.text_content, encoding="utf-8")

            logger.info("Conversion successful: %s -> %s", source, output_file)

            return output_file

        except Exception:
            logger.exception("Conversion failed: %s", source)
            raise
