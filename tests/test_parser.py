
from document_intelligence.section_extractor import (
    clean_text,
    extract_sections,
    extract_project_candidates
)


def test_clean_text():

    text = "Python    Java\n\n\nSQL"

    result = clean_text(text)

    assert result == "Python Java\n\nSQL"


def test_extract_sections():

    text = """
    SUMMARY

    Python developer

    SKILLS

    Python, Java, SQL

    PROJECTS

    MovieClash
    Developed using Java and Spring Boot

    EDUCATION

    B.Tech CSE
    """

    result = extract_sections(text)

    assert "summary" in result
    assert "skills" in result
    assert "projects" in result
    assert "education" in result


def test_project_extraction():

    sections = {
        "projects": """
        MovieClash
        Developed using Java and Spring Boot
        Smart Waste
        Developed using Python and IoT
        """
    }

    projects = extract_project_candidates(
        sections
    )

    assert len(projects) == 2

    assert "MovieClash" in projects[0]
    assert "Smart Waste" in projects[1]


def test_empty_projects():

    result = extract_project_candidates({})

    assert result == []
