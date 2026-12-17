# Nexora

**A local-first document conversion platform built for AI-powered workflows.**

Nexora transforms documents from different file formats into Markdown, making information easier to process, search, and integrate into AI assistants and knowledge-management systems.

The goal is to build a unified document infrastructure that connects files, knowledge, and AI tools through a modular and extensible platform.

## Features

- PDF to Markdown conversion
- DOCX to Markdown conversion
- XLSX to Markdown conversion
- PPTX to Markdown conversion
- Markdown processing
- Single-document conversion
- Batch folder processing
- Recursive folder processing
- Automatic output naming
- Custom output directory support
- File validation and error handling
- Application logging

## Tech Stack

- **Language:** Python 3.12+
- **Document Processing:** Microsoft MarkItDown
- **Testing:** pytest

## Project Structure

```text
Nexora/
├── input/                  # Source documents
├── output/                 # Converted Markdown files
├── logs/                   # Application logs
├── src/
│   ├── converter.py        # Document conversion logic
│   ├── batch_processor.py  # Batch and recursive processing
│   └── logger.py           # Logging configuration
├── tests/                  # Test cases
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
└── README.md
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/the-tushar-sonar/Nexora.git
cd Nexora
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

**Linux / macOS / WSL:**

```bash
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Convert a Single Document

```bash
python main.py input/sample.pdf
```

### Batch Conversion

Convert all supported documents inside a folder:

```bash
python main.py --batch input/
```

### Recursive Folder Conversion

Include documents from subdirectories:

```bash
python main.py --batch input/ --recursive
```

### Specify a Custom Output Directory

```bash
python main.py --batch input/ --recursive --output converted/
```

## Running Tests

Execute the test suite using:

```bash
pytest -v
```

## Roadmap

Nexora is being developed incrementally, with a focus on modularity, extensibility, and local-first document processing.

- [x] **V1 – Document Converter:** Core document conversion, batch processing, validation, and logging.
- [ ] **V2 – Smart Extraction & OCR:** Extract text, tables, and content from scanned documents.
- [ ] **V3 – MCP Integration:** Expose document operations and knowledge through the Model Context Protocol.
- [ ] **V4 – Web Dashboard:** Build a web interface for document management and conversion.
- [ ] **V5 – Personal Knowledge Base:** Introduce indexing, semantic search, and Retrieval-Augmented Generation (RAG).

## Project Vision

**One platform. Multiple interfaces. Connected knowledge.**

Nexora aims to become a local-first, AI-independent document infrastructure platform that makes personal and professional information accessible through standardized interfaces such as MCP and REST APIs.

## License

To be decided.
