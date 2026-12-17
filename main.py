import argparse

from src.converter import DocumentConverter
from src.batch_processor import BatchProcessor
from src.logger import setup_logger


def main():

    logger = setup_logger()

    parser = argparse.ArgumentParser(description="Universal AI Document Bridge")

    parser.add_argument("input", nargs="?", help="Input document or directory")

    parser.add_argument("--batch", action="store_true", help="Process an entire folder")

    parser.add_argument("--output", default="output", help="Output directory")

    parser.add_argument(
        "--recursive", action="store_true", help="Include documents in subdirectories"
    )

    args = parser.parse_args()

    if not args.input:
        parser.error("Please provide an input path.")

    try:

        if args.batch:

            processor = BatchProcessor()

            results = processor.process_folder(
                input_dir=args.input,
                output_dir=args.output,
                recursive=args.recursive,
            )

            print("\n========== BATCH SUMMARY ==========")
            print(f"Total:      {results['total']}")
            print(f"Successful: {len(results['successful'])}")
            print(f"Failed:     {len(results['failed'])}")

            if results["failed"]:
                print("\nFailed documents:")

                for item in results["failed"]:
                    print(f"- {item['input']}: {item['error']}")

        else:

            converter = DocumentConverter()

            output_file = converter.convert_file(
                input_file=args.input,
                output_dir=args.output,
            )

            print(f"\nConversion successful: {output_file}")

    except (FileNotFoundError, ValueError) as error:

        logger.error("%s", error)
        print(f"\nError: {error}")

    except Exception:

        logger.exception("Unexpected application error")
        print("\nAn unexpected error occurred. Check logs/app.log.")


if __name__ == "__main__":
    main()
