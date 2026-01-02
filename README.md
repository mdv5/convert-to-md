# convert-to-md (v0)

`convert-to-md` is a small, focused prototype for converting PDF documents into clean Markdown files.

This repository is intentionally scoped as **v0**: a reliable document ingestion and normalization step that serves as the foundation for a future **AI-powered note-taking and personal knowledge management system**.

---

## Goal

The goal of this project is to make it easy to:

- Ingest documents from a local or iCloud-synced folder
- Convert PDFs into readable Markdown
- Produce deterministic, file-based outputs that can be indexed, edited, or enriched later

Future iterations will layer AI capabilities (summarization, embeddings, retrieval) on top of this ingestion pipeline. This version focuses on getting the basics right.

---

## What it does (v0)

- Reads one or more `.pdf` files
- Extracts text page-by-page
- Cleans up spacing and page-number artifacts
- Writes a `.md` file with the same base name
- Supports configurable input/output paths via CLI arguments

By default, the script is configured to work with iCloud Drive folders on macOS.

---

## Architecture / Pipeline (v0)

At a high level, `convert-to-md` follows a simple, file-based ingestion pipeline:

```
PDF files
   ↓
Input directory (local or iCloud-synced)
   ↓
Text extraction (pdfplumber)
   ↓
Basic cleanup (spacing, page numbers)
   ↓
Markdown files (.md)
   ↓
Output directory (ready for PKM / indexing)
```

### Design principles

- **Deterministic**: The same input PDF always produces the same Markdown output
- **Stateless**: No database or external services required
- **Composable**: Output files are designed to be consumed by downstream tools
- **Incremental by design**: Future AI steps can be layered on without changing ingestion

This architecture intentionally separates **document ingestion** from **AI enrichment**, making it easier to evolve the system over time.

---

## Folder conventions

### Default (iCloud-based) paths

If no CLI arguments are provided, the script uses the following folders:

**Input (PDFs):**
```
~/Library/Mobile Documents/com~apple~CloudDocs/kb_files/doc_in_preprocessing
```

**Output (Markdown):**
```
~/Library/Mobile Documents/com~apple~CloudDocs/kb_files/doc_out_postprocessing
```

If these folders do not exist, create them before running the script.

### Custom paths
You can override both input and output locations using CLI arguments (see below).

---

## Requirements

- Python 3.10+
- macOS (tested)
- iCloud Drive enabled (only required if using default paths)

---

## Setup

### 1) Clone the repository
```bash
git clone <YOUR_REPO_URL>
cd convert-to-md
```

### 2) Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3) Install dependencies
```bash
pip install pdfplumber
```

(Optional)
```bash
pip freeze > requirements.txt
```

---

## How to run

### Default behavior (iCloud folders)
Converts all PDFs found in the default input directory:

```bash
python convert.py
```

---

### Convert a single PDF
```bash
python convert.py --input-file "/path/to/file.pdf"
```

---

### Convert all PDFs from a custom folder
```bash
python convert.py --input-dir "/path/to/input_pdfs"
```

---

### Write output to a custom folder
```bash
python convert.py --output-dir "/path/to/output_md"
```

---

### View all options
```bash
python convert.py -h
```

---

## Known limitations (v0)

- No AI processing (summaries, embeddings, or search)
- No formatting reconstruction (headings, lists, tables)
- Existing Markdown files are overwritten by default
- PDF extraction quality depends on the source document

---

## Roadmap

Planned future enhancements include:

- Skip / overwrite controls for existing files
- Improved Markdown structure
- DOCX support
- Chunking and embeddings for retrieval
- AI-assisted summaries and note enrichment

---

## License

MIT (see LICENSE.txt)