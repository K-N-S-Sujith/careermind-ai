
from knowledge_normalization.project_analyzer import ProjectAnalyzer
from knowledge_normalization.skill_extractor import SkillExtractor


project_text = """
Todo SaaS Platform | React.js, Node.js, MongoDB, Redis

Developed a full-stack SaaS-based Todo application
with JWT authentication and Google OAuth integration.

Implemented premium subscription features using
Razorpay payment gateway.

Added Multi-Factor Authentication using TOTP.

Built RESTful APIs for authentication and todo management.

Improved application performance using Redis caching.
"""


def test_project_analyzer():
    analyzer = ProjectAnalyzer()

    result = analyzer.analyze_project(project_text)

    assert result.project_name
    assert result.project_summary
    assert result.source_text == project_text

    print("\nNormalized Project:")
    print(result.model_dump_json(indent=4))


def test_skill_extractor():
    extractor = SkillExtractor()

    skills = extractor.extract_skills(project_text)

    assert isinstance(skills, list)

    print("\nExtracted Skills:")
    for skill in skills:
        print(skill.model_dump())
