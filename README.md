
# Universal AI Document Bridge

A local-first document conversion utility that transforms
different document formats into Markdown for use with
AI assistants and knowledge-management workflows.

## Features

- PDF to Markdown
- DOCX to Markdown
- XLSX to Markdown
- PPTX to Markdown
- Markdown processing
- Single-document conversion
- Batch folder processing
- Recursive folder processing
- Automatic output naming
- File validation and error handling
- Application logging

## Tech Stack

- Python 3.12+
- Microsoft MarkItDown
- pytest

## Project Structure

universal-ai-document-bridge/
├── input/
├── output/
├── logs/
├── src/
│   ├── converter.py
│   ├── batch_processor.py
│   └── logger.py
├── tests/
├── main.py
├── requirements.txt
└── README.md

## Installation

Clone the repository:

git clone <YOUR_REPOSITORY_URL>

cd universal-ai-document-bridge

Create virtual environment:

python3 -m venv .venv

Activate it:

source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt

## Usage

Single document:

python main.py input/sample.pdf

Batch conversion:

python main.py --batch input/

Recursive conversion:

python main.py --batch input/ --recursive

Custom output:

python main.py --batch input/ --recursive --output converted/

## Run Tests

pytest -v

## Roadmap

- V1: Document Converter
- V2: Smart Extraction and OCR
- V3: MCP Integration
- V4: Web Dashboard
- V5: Personal Knowledge Base

## License

To be decided.
