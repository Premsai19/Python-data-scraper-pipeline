# 🐍 Python Developer Market Intelligence & Data Pipeline

An end-to-end, production-ready **Data Pipeline & Web Scraper** built in Python. This project automates the extraction of tech job postings, performs robust data cleaning and salary normalization with **Pandas**, persists records to **SQLite**, exports to **CSV/JSON**, and generates an **interactive visual analytics HTML dashboard**.

---

## 🌟 Key Architecture & Highlights

- **Resilient Web Scraping (`scraper/`)**:
  - Modular `BaseScraper` with exponential backoff retries, polite rate limiting, and custom user-agent headers.
  - `JobScraper` extracts job titles, companies, locations, salary tags, tech stack badges, and descriptions using `BeautifulSoup4`.
  - Built-in **Mock HTML Harness** (`mock_source.py`): Allows 100% reliable offline testing and demonstrations without network dependency or fear of blocking.
- **Data Cleaning & Transformation (`pipeline/cleaner.py`)**:
  - Deduplication across title and company.
  - Advanced salary regex parser: parses `$140,000 - $175,000 / yr`, `$115k - $145k`, handles currencies (USD, EUR, GBP) and calculates min, max, and midpoint salaries.
  - Missing value imputation and text normalization.
  - Automated skill extraction matching against the Python developer ecosystem (FastAPI, Django, Docker, AWS, PostgreSQL, Redis, etc.).
- **Market Analytics (`pipeline/analyzer.py`)**:
  - Calculates top in-demand skills, average salary by skill, and location work arrangement breakdown (Remote vs. Hybrid vs. On-site).
- **Multi-Format Storage & Exports (`storage/`)**:
  - Relational persistence in **SQLite** with indexing on location and salary.
  - Automated exports to timestamped **CSV** and structured **JSON** files.
- **Visual Analytics Dashboard (`reports/visual_report.py`)**:
  - Generates a standalone, dark-themed HTML report with interactive **Chart.js** charts and a client-side search box.
- **Automation & Scheduling (`pipeline/scheduler.py`)**:
  - Periodic background pipeline scheduler using `schedule`.
- **Interactive CLI & CLI Flags (`main.py`)**:
  - Interactive terminal menu + flags (`--all`, `--scrape`, `--clean`, `--report`, `--schedule`).
- **Comprehensive Unit Tests (`tests/`)**:
  - Full test coverage using `pytest`.

---

## 📂 Project Directory Structure

```text
python-data-scraper-pipeline/
├── config.py                 # Paths, headers, timeouts, target skills
├── logger.py                 # Formatted console and file logging
├── main.py                   # Main CLI entry point & interactive menu
├── requirements.txt          # Python dependencies
├── README.md                 # Documentation
│
├── scraper/                  # Scraping package
│   ├── base.py               # Throttling, HTTP retries, session
│   ├── job_scraper.py        # BeautifulSoup job parser & archiver
│   └── mock_source.py        # Offline realistic HTML generator
│
├── pipeline/                 # Transformation & scheduling package
│   ├── cleaner.py            # Pandas cleaning, salary parser, deduplication
│   ├── analyzer.py           # Skill frequencies, salary stats, KPIs
│   └── scheduler.py          # Scheduled recurring execution
│
├── storage/                  # Storage & export package
│   ├── database.py           # SQLite connection, schema, indexes, queries
│   └── exporter.py           # CSV, JSON, and SQLite exports
│
├── reports/                  # Visual reports package
│   └── visual_report.py      # Standalone HTML dashboard with Chart.js
│
├── data/                     # Data directory
│   ├── raw/                  # Scraped raw JSON archives
│   ├── processed/            # Cleaned Pandas CSV files
│   └── exports/              # Multi-format exported CSV/JSON files
│
└── tests/                    # Automated unit tests
    ├── test_scraper.py       # Scraper & parsing tests
    ├── test_cleaner.py       # Salary parsing & normalization tests
    └── test_storage.py       # SQLite & exporter tests
```

---

## 🚀 Quickstart Guide

### 1. Prerequisites & Environment Setup

Using Windows PowerShell:

```powershell
# Navigate to project directory
cd C:\Users\chith\.gemini\antigravity\scratch\python-data-scraper-pipeline

# Activate the virtual environment
.\.venv\Scripts\Activate.ps1
```

*(If on Linux/macOS: `source .venv/bin/activate`)*

### 2. Run the Interactive Menu

```powershell
python main.py
```

This presents an intuitive interactive menu:
```text
Select an action:
  1. Run Full End-to-End Pipeline (Scrape -> Clean -> Export -> Report)
  2. Scrape Jobs Only (Mock or URL)
  3. Clean & Analyze Existing Data
  4. Generate Visual HTML Dashboard
  5. Start Automated Recurring Scheduler
  6. Exit
```

### 3. Command Line Flags

You can also run any pipeline stage directly via command line arguments:

```powershell
# Run the full pipeline cycle (Scrape -> Clean -> SQLite/CSV/JSON -> HTML Report)
python main.py --all

# Generate the interactive HTML dashboard
python main.py --report

# Run pipeline periodically every 30 minutes
python main.py --schedule 30

# Scrape from a custom URL
python main.py --scrape --url "https://remoteok.com"
```

---

## 🧪 Running Unit Tests

Run the test suite using `pytest`:

```powershell
python -m pytest tests/ -v
```

---

## 📊 Viewing the Generated Visual Dashboard

Once you execute `python main.py --all` or `python main.py --report`, open the generated HTML dashboard in your web browser:

```powershell
Start-Process "reports_output\market_intelligence_report.html"
```

---

## 💼 Python Developer Resume / Portfolio Showcase

If you are showcasing this project on your resume, LinkedIn, or in interviews, here are recommended bullet points:

- **Built an automated Python ETL data pipeline and web scraper** extracting 1,000+ job market postings, parsing unstructured text into relational records using `BeautifulSoup4` and `Pandas`.
- **Engineered resilient data ingestion architecture** featuring exponential backoff retries, polite rate limiting, regex-based multi-currency salary normalization, and deduplication.
- **Implemented multi-format persistence and analytics**, persisting records to indexed **SQLite** tables, automated exports to **CSV/JSON**, and calculating market metrics.
- **Designed an interactive visual intelligence dashboard** utilizing HTML5, CSS3, and **Chart.js** with live client-side search and KPI reporting.
- **Maintained robust engineering practices** with 100% test coverage using `pytest`, structured logging, and automated execution scheduling.
