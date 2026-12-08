
import argparse
import json

from pathlib import Path

from document_intelligence.pdf_parser import extract_pdf
from document_intelligence.docx_parser import extract_docx

from document_intelligence.section_extractor import (
    extract_sections,
    extract_project_candidates
)

from config import (
    SUPPORTED_EXTENSIONS,
    MAX_FILE_SIZE
)


def process_resume(file_path: str):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            "Resume file does not exist"
        )

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            "Only PDF and DOCX files are supported"
        )

    if path.stat().st_size > MAX_FILE_SIZE:
        raise ValueError(
            "Resume exceeds the 5 MB limit"
        )

    if path.suffix.lower() == ".pdf":

        document = extract_pdf(str(path))

    else:

        document = extract_docx(str(path))

    raw_text = document["full_text"]

    if not raw_text.strip():
        raise ValueError(
            "No readable text found in resume"
        )

    sections = extract_sections(raw_text)

    projects = extract_project_candidates(
        sections
    )

    result = {
        "document": document["filename"],
        "file_type": document["file_type"],
        "sections": sections,
        "project_candidates": projects
    }

    return result


def main():

    parser = argparse.ArgumentParser(
        description="CareerMind AI - Resume Intelligence"
    )

    parser.add_argument(
        "resume",
        help="Path to PDF or DOCX resume"
    )

    args = parser.parse_args()

    try:

        result = process_resume(args.resume)

        output_path = Path("data/processed/resume_analysis.json")

        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            output_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                result,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("\nResume processed successfully!")

        print(
            json.dumps(
                result,
                indent=4,
                ensure_ascii=False
            )
        )

        print(
            f"\nSaved output: {output_path}"
        )

    except Exception as error:

        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
