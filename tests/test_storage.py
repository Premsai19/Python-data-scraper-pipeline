"""
Unit tests for DatabaseManager and DataExporter.
"""

import pytest
import pandas as pd
from pathlib import Path
from storage.database import DatabaseManager
from storage.exporter import DataExporter

@pytest.fixture
def temp_db(tmp_path):
    """Provides an isolated temporary SQLite database for testing."""
    test_db_path = tmp_path / "test_jobs.sqlite"
    return DatabaseManager(db_path=test_db_path)

def test_sqlite_insert_and_fetch(temp_db):
    """Verify SQLite table creation, row insertion, and queries."""
    sample_df = pd.DataFrame([{
        "title": "Python Developer",
        "company": "Tech Corp",
        "location": "Remote",
        "location_type": "Remote",
        "employment_type": "Full-time",
        "min_salary": 100000.0,
        "max_salary": 120000.0,
        "avg_salary": 110000.0,
        "currency": "USD",
        "salary_raw": "$100k - $120k",
        "skills_str": "Python, FastAPI",
        "skills_count": 2,
        "description": "Building microservices",
        "source_url": "https://example.com/job/1",
        "posted_date": "2026-11-28",
        "scraped_at": "2026-11-28 12:00:00"
    }])

    rows_inserted = temp_db.insert_jobs(sample_df)
    assert rows_inserted == 1

    records = temp_db.fetch_all(limit=10)
    assert len(records) == 1
    assert records[0]["company"] == "Tech Corp"
    assert records[0]["avg_salary"] == 110000.0

def test_exporter_csv_and_json(tmp_path, monkeypatch):
    """Verify CSV and JSON exports generate valid files."""
    monkeypatch.setattr("storage.exporter.EXPORTS_DIR", tmp_path)
    
    exporter = DataExporter()
    df = pd.DataFrame([{"title": "Engineer", "company": "Alpha", "avg_salary": 130000.0}])
    
    csv_path = exporter.export_csv(df, "test.csv")
    json_path = exporter.export_json(df, "test.json")

    assert csv_path.exists()
    assert json_path.exists()
    assert csv_path.stat().st_size > 0
    assert json_path.stat().st_size > 0
