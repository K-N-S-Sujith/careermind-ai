from job_discovery.job_fetcher import JobFetcher


def test_fetch_jobs_by_query():
    fetcher = JobFetcher()
    jobs = fetcher.fetch_jobs(query="Backend")

    assert len(jobs) >= 1
    assert any("Backend" in job.title for job in jobs)


def test_fetch_jobs_with_location_filter():
    fetcher = JobFetcher()
    jobs = fetcher.fetch_jobs(location="Chennai")

    assert len(jobs) == 1
    assert jobs[0].company == "SmartCity Solutions"
