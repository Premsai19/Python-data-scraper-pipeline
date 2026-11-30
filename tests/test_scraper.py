"""
Unit tests for the JobScraper and HTML parsing logic.
"""

import pytest
from scraper.job_scraper import JobScraper
from scraper.mock_source import MOCK_JOB_LISTINGS_HTML

def test_job_scraper_parsing():
    """Verify that JobScraper correctly extracts all job fields from HTML."""
    scraper = JobScraper()
    jobs = scraper.parse_job_cards(MOCK_JOB_LISTINGS_HTML)

    assert len(jobs) >= 9
    first = jobs[0]
    assert "title" in first
    assert "company" in first
    assert "salary_raw" in first
    assert "tags" in first
    assert first["title"] == "Senior Python Backend Engineer"
    assert first["company"] == "Apex Cloud Systems"
    assert "FastAPI" in first["tags"]

def test_scraper_mock_source_fallback():
    """Verify fallback to mock source when no URL is provided."""
    scraper = JobScraper()
    jobs = scraper.scrape_from_source(target_url=None)
    assert len(jobs) > 0
    assert any("Python" in j["title"] for j in jobs)
