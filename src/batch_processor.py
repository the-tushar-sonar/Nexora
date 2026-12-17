import logging
from pathlib import Path

from src.converter import DocumentConverter

logger = logging.getLogger(__name__)


class BatchProcessor:

    def __init__(self):
        self.converter = DocumentConverter()

    def process_folder(
        self,
        input_dir: str,
        output_dir: str = "output",
        recursive: bool = False,
    ) -> dict:

        source_dir = Path(input_dir)

        if not source_dir.exists():
            raise FileNotFoundError(f"Input directory not found: {source_dir}")

        if not source_dir.is_dir():
            raise ValueError(f"Not a directory: {source_dir}")

        files = source_dir.rglob("*") if recursive else source_dir.iterdir()

        supported_files = sorted(
            file
            for file in files
            if file.is_file()
            and file.suffix.lower() in self.converter.SUPPORTED_EXTENSIONS
        )

        results = {
            "total": len(supported_files),
            "successful": [],
            "failed": [],
        }

        logger.info("Starting batch processing: %s", source_dir)

        for file in supported_files:

            try:

                relative_path = file.relative_to(source_dir)

                output_file = self.converter.convert_file(
                    input_file=str(file),
                    output_dir=output_dir,
                    relative_path=relative_path,
                )

                results["successful"].append(
                    {
                        "input": str(file),
                        "output": str(output_file),
                    }
                )

                print(f"[SUCCESS] {file.name}")

            except Exception as error:

                results["failed"].append(
                    {
                        "input": str(file),
                        "error": str(error),
                    }
                )

                logger.exception("Batch conversion failed: %s", file)

                print(f"[FAILED] {file.name}: {error}")

        logger.info(
            "Batch completed. Total=%d, Successful=%d, Failed=%d",
            results["total"],
            len(results["successful"]),
            len(results["failed"]),
        )

        return results
