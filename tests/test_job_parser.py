from job_discovery.job_parser import JobParser


def test_parse_raw_job():
    parser = JobParser()
    raw_text = """
    Python Backend Developer
    Company: TechCorp
    Location: Bengaluru
    <p>Build REST APIs using FastAPI and PostgreSQL.</p>
    """

    posting = parser.parse_raw_job(job_id="j-101", raw_text=raw_text)

    assert posting.job_id == "j-101"
    assert posting.title == "Python Backend Developer"
    assert posting.company == "TechCorp"
    assert posting.location == "Bengaluru"
    assert "<p>" not in posting.raw_description
