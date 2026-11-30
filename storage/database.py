"""
SQLite Database manager.
Provides persistence, schema migrations, and queries for scraped jobs.
"""

import sqlite3
from typing import List, Dict, Any, Optional
import pandas as pd
from config import DB_PATH
from logger import logger

class DatabaseManager:
    """Manages SQLite database connections and table operations for job listings."""

    def __init__(self, db_path=DB_PATH):
        self.db_path = str(db_path)
        self.init_db()

    def get_connection(self) -> sqlite3.Connection:
        """Returns a database connection with dict-like row factories."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def init_db(self) -> None:
        """Initializes jobs table schema and indexes if they do not exist."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS jobs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    company TEXT NOT NULL,
                    location TEXT,
                    location_type TEXT,
                    employment_type TEXT,
                    min_salary REAL,
                    max_salary REAL,
                    avg_salary REAL,
                    currency TEXT,
                    salary_raw TEXT,
                    matched_skills TEXT,
                    skills_count INTEGER,
                    description TEXT,
                    source_url TEXT,
                    posted_date TEXT,
                    scraped_at TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(title, company)
                )
            """)
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_jobs_location_type ON jobs(location_type)")
            cursor.execute("CREATE INDEX IF NOT EXISTS idx_jobs_avg_salary ON jobs(avg_salary)")
            conn.commit()
            logger.info("Initialized SQLite database schema successfully.")

    def insert_jobs(self, df: pd.DataFrame) -> int:
        """
        Inserts cleaned DataFrame jobs into database with duplicate conflict replacement.
        
        Args:
            df: Cleaned jobs DataFrame.
            
        Returns:
            Number of rows inserted/updated.
        """
        if df.empty:
            return 0

        records_inserted = 0
        with self.get_connection() as conn:
            cursor = conn.cursor()
            for _, row in df.iterrows():
                try:
                    cursor.execute("""
                        INSERT INTO jobs (
                            title, company, location, location_type, employment_type,
                            min_salary, max_salary, avg_salary, currency, salary_raw,
                            matched_skills, skills_count, description, source_url,
                            posted_date, scraped_at
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        ON CONFLICT(title, company) DO UPDATE SET
                            location=excluded.location,
                            location_type=excluded.location_type,
                            min_salary=excluded.min_salary,
                            max_salary=excluded.max_salary,
                            avg_salary=excluded.avg_salary,
                            matched_skills=excluded.matched_skills,
                            skills_count=excluded.skills_count,
                            scraped_at=excluded.scraped_at
                    """, (
                        row.get("title", ""),
                        row.get("company", ""),
                        row.get("location", ""),
                        row.get("location_type", ""),
                        row.get("employment_type", ""),
                        row.get("min_salary"),
                        row.get("max_salary"),
                        row.get("avg_salary"),
                        row.get("currency"),
                        row.get("salary_raw", ""),
                        row.get("skills_str", ""),
                        row.get("skills_count", 0),
                        row.get("description", ""),
                        row.get("source_url", ""),
                        row.get("posted_date", ""),
                        row.get("scraped_at", "")
                    ))
                    records_inserted += 1
                except Exception as e:
                    logger.error(f"Error inserting row into SQLite: {e}")
            conn.commit()

        logger.info(f"Upserted {records_inserted} job records into SQLite DB.")
        return records_inserted

    def fetch_all(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Fetches stored jobs as a list of dictionaries."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM jobs ORDER BY id DESC LIMIT ?", (limit,))
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
