import pdfplumber
from pathlib import Path
import re

INPUT_DIR = Path.home() / "Library/Mobile Documents/com~apple~CloudDocs/kb_files/doc_in_preprocessing"
OUTPUT_DIR = Path.home() / "Library/Mobile Documents/com~apple~CloudDocs/kb_files/doc_out_postprocessing"

OUTPUT_DIR.mkdir(exist_ok=True)

def clean_text(text: str) -> str:
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"Page \d+", "", text)
    return text.strip()

def pdf_to_markdown(pdf_path: Path):
    md_text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                md_text += page_text + "\n\n"

    md_text = clean_text(md_text)

    output_file = OUTPUT_DIR / (pdf_path.stem + ".md")
    output_file.write_text(md_text, encoding="utf-8")

    print(f"✅ Converted: {pdf_path.name} → {output_file.name}")

def main():
    for pdf in INPUT_DIR.glob("*.pdf"):
        pdf_to_markdown(pdf)

if __name__ == "__main__":
    main()
