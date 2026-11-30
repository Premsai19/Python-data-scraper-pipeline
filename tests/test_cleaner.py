"""
Unit tests for Pandas DataCleaner and salary normalization.
"""

import pytest
import pandas as pd
from pipeline.cleaner import DataCleaner

def test_salary_parsing():
    """Test various real-world salary string patterns."""
    # Range with commas
    min_s, max_s, avg_s, curr = DataCleaner.parse_salary("$140,000 - $175,000 / year")
    assert min_s == 140000.0
    assert max_s == 175000.0
    assert avg_s == 157500.0
    assert curr == "USD"

    # 'k' abbreviation
    min_s, max_s, avg_s, curr = DataCleaner.parse_salary("$115k - $145k")
    assert min_s == 115000.0
    assert max_s == 145000.0
    assert avg_s == 130000.0

    # Non-disclosed or competitive
    min_s, max_s, avg_s, curr = DataCleaner.parse_salary("Competitive")
    assert min_s is None
    assert max_s is None
    assert avg_s is None

def test_location_normalization():
    """Test categorization of locations."""
    assert DataCleaner.normalize_location("Remote, US") == "Remote"
    assert DataCleaner.normalize_location("New York, NY (Hybrid)") == "Hybrid"
    assert DataCleaner.normalize_location("Austin, TX") == "Austin, TX"

def test_deduplication():
    """Verify that duplicate jobs with identical title and company are removed."""
    raw_sample = [
        {"title": "Dev", "company": "Acme", "salary_raw": "$100k", "location": "Remote"},
        {"title": "Dev", "company": "Acme", "salary_raw": "$100k", "location": "Remote"},
        {"title": "Dev 2", "company": "Beta", "salary_raw": "$120k", "location": "Remote"}
    ]
    df = DataCleaner.clean_jobs(raw_sample)
    assert len(df) == 2
    assert set(df["company"]) == {"Acme", "Beta"}
