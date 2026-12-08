
import fitz
from pathlib import Path


def extract_pdf_text(file_path: str):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

    if path.suffix.lower() != ".pdf":
        raise ValueError("Invalid PDF file")

    extracted_pages = []

    with fitz.open(path) as pdf:

        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text("text")

            extracted_pages.append({
                "page_number": page_number,
                "text": text.strip()
            })

    return extracted_pages


def extract_pdf(file_path: str):

    pages = extract_pdf_text(file_path)

    full_text = "\n".join(
        page["text"] for page in pages
    )

    return {
        "filename": Path(file_path).name,
        "file_type": "pdf",
        "total_pages": len(pages),
        "pages": pages,
        "full_text": full_text
    }

