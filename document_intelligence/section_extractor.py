
import re


SECTION_ALIASES = {
    "summary": [
        "summary",
        "professional summary",
        "profile",
        "objective",
        "career objective"
    ],

    "skills": [
        "skills",
        "technical skills",
        "core competencies",
        "technical expertise"
    ],

    "projects": [
        "projects",
        "academic projects",
        "personal projects",
        "project experience"
    ],

    "experience": [
        "experience",
        "work experience",
        "professional experience",
        "internship"
    ],

    "education": [
        "education",
        "academic qualifications",
        "qualifications"
    ],

    "certifications": [
        "certifications",
        "certificates",
        "courses"
    ]
}


def clean_text(text: str):

    text = text.replace("\r", "\n")

    text = re.sub(r"[ \t]+", " ", text)

    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def identify_heading(line: str):

    normalized = line.strip().lower()

    normalized = re.sub(
        r"[:\-]+$",
        "",
        normalized
    )

    for section, aliases in SECTION_ALIASES.items():

        if normalized in aliases:
            return section

    return None


def extract_sections(text: str):

    text = clean_text(text)

    sections = {
        "other": ""
    }

    current_section = "other"

    for line in text.splitlines():

        heading = identify_heading(line)

        if heading:

            current_section = heading

            sections.setdefault(
                current_section,
                ""
            )

        else:

            sections[current_section] += (
                line + "\n"
            )

    return {
        section: content.strip()
        for section, content in sections.items()
        if content.strip()
    }


def extract_project_candidates(sections: dict):

    project_text = sections.get(
        "projects",
        ""
    )

    if not project_text:
        return []

    lines = project_text.splitlines()

    projects = []

    current_project = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Heuristic: bullets or longer description sentences continue the current project.
        is_bullet = line.startswith(
            ("-", "*", "•")
        )
        is_new_title = not is_bullet and len(line.split()) <= 4

        if current_project and is_new_title:

            projects.append(
                " ".join(current_project)
            )

            current_project = []

        current_project.append(
            line.lstrip("-*• ").strip()
        )

    if current_project:

        projects.append(
            " ".join(current_project)
        )

    return projects
