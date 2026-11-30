"""
Configuration module for the Python Data Pipeline & Web Scraper.
Centralizes directory paths, scraping parameters, and analysis settings.
"""

from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# Data directories
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EXPORTS_DIR = DATA_DIR / "exports"
REPORTS_DIR = BASE_DIR / "reports_output"
LOGS_DIR = BASE_DIR / "logs"

# Ensure all runtime directories exist
for directory in [DATA_DIR, RAW_DATA_DIR, PROCESSED_DATA_DIR, EXPORTS_DIR, REPORTS_DIR, LOGS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Database
DB_PATH = DATA_DIR / "market_jobs.sqlite"

# Scraper Settings
DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36 PythonMarketScraper/1.0"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}
REQUEST_TIMEOUT = 12  # seconds
RATE_LIMIT_DELAY = 1.0  # seconds between HTTP requests
MAX_RETRIES = 3
BACKOFF_FACTOR = 1.5

# Pipeline Settings
TARGET_SKILLS = [
    "Python", "FastAPI", "Django", "Flask", "Docker", "Kubernetes",
    "AWS", "GCP", "Azure", "PostgreSQL", "MySQL", "MongoDB", "Redis",
    "Pandas", "NumPy", "SQLAlchemy", "Git", "Linux", "REST API",
    "GraphQL", "CI/CD", "Machine Learning", "Celery", "Kafka", "PyTest"
]

DEFAULT_SCHEDULE_INTERVAL_MINUTES = 60
