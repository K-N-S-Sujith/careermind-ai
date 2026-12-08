
from docx import Document
from pathlib import Path


def extract_docx(file_path: str):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"DOCX file not found: {file_path}"
        )

    if path.suffix.lower() != ".docx":
        raise ValueError("Invalid DOCX file")

    document = Document(path)

    paragraphs = []

    for paragraph_number, paragraph in enumerate(
        document.paragraphs,
        start=1
    ):

        text = paragraph.text.strip()

        if text:
            paragraphs.append({
                "paragraph_number": paragraph_number,
                "text": text
            })

    full_text = "\n".join(
        paragraph["text"]
        for paragraph in paragraphs
    )

    return {
        "filename": path.name,
        "file_type": "docx",
        "total_paragraphs": len(paragraphs),
        "paragraphs": paragraphs,
        "full_text": full_text
    }
