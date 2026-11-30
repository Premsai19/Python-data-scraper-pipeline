"""
Data Cleaning and Normalization module using Pandas.
Handles missing values, deduplication, currency/salary parsing, and text standardization.
"""

import re
from datetime import datetime
from typing import List, Dict, Any, Tuple, Optional
import pandas as pd
from config import TARGET_SKILLS, PROCESSED_DATA_DIR
from logger import logger

class DataCleaner:
    """Cleans and standardizes raw job posting data into analytics-ready DataFrames."""

    @staticmethod
    def parse_salary(salary_raw: Optional[str]) -> Tuple[Optional[float], Optional[float], Optional[float], Optional[str]]:
        """
        Extracts min_salary, max_salary, avg_salary, and currency from raw text strings.
        
        Examples:
            "$140,000 - $175,000 / year" -> (140000.0, 175000.0, 157500.0, "USD")
            "$115k - $145k"               -> (115000.0, 145000.0, 130000.0, "USD")
            "Competitive"                 -> (None, None, None, None)
        """
        if not salary_raw or str(salary_raw).strip().lower() in ["competitive", "not disclosed", "unspecified", "none", ""]:
            return None, None, None, None

        raw = str(salary_raw).strip()
        
        # Detect currency symbol or name
        currency = "USD"
        if "€" in raw or "eur" in raw.lower():
            currency = "EUR"
        elif "£" in raw or "gbp" in raw.lower():
            currency = "GBP"
        elif "₹" in raw or "inr" in raw.lower():
            currency = "INR"

        # Regex matching numbers with commas or 'k' suffix
        matches = re.findall(r"(\d+(?:,\d+)*(?:\.\d+)?)\s*(k|K)?", raw)
        numbers = []
        for val_str, k_suffix in matches:
            val = float(val_str.replace(",", ""))
            if k_suffix.lower() == "k":
                val *= 1000
            numbers.append(val)

        if len(numbers) == 1:
            return numbers[0], numbers[0], numbers[0], currency
        elif len(numbers) >= 2:
            min_sal = min(numbers[0], numbers[1])
            max_sal = max(numbers[0], numbers[1])
            avg_sal = round((min_sal + max_sal) / 2.0, 2)
            return min_sal, max_sal, avg_sal, currency

        return None, None, None, None

    @staticmethod
    def normalize_location(location_str: str) -> str:
        """Categorizes and standardizes location strings into Remote, Hybrid, or On-site."""
        if not location_str or pd.isna(location_str):
            return "Unspecified"
        loc = str(location_str).strip()
        loc_lower = loc.lower()
        if "remote" in loc_lower:
            return "Remote"
        elif "hybrid" in loc_lower:
            return "Hybrid"
        return loc

    @classmethod
    def clean_jobs(cls, raw_records: List[Dict[str, Any]]) -> pd.DataFrame:
        """
        Executes full data cleaning and normalization pipeline.
        
        Args:
            raw_records: List of raw scraped dictionaries.
            
        Returns:
            Cleaned and normalized pandas DataFrame.
        """
        if not raw_records:
            logger.warning("No raw records provided for cleaning.")
            return pd.DataFrame()

        df = pd.DataFrame(raw_records)
        initial_count = len(df)
        logger.info(f"Starting data cleaning pipeline for {initial_count} records.")

        # Ensure all standard columns exist with sensible defaults
        today_str = datetime.utcnow().strftime("%Y-%m-%d")
        now_str = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
        column_defaults = {
            "title": "Unknown Title",
            "company": "Unknown Company",
            "location": "Unspecified",
            "employment_type": "Full-time",
            "description": "",
            "salary_raw": "",
            "posted_date": today_str,
            "source_url": "",
            "scraped_at": now_str
        }
        for col, default_val in column_defaults.items():
            if col not in df.columns:
                df[col] = default_val

        if "tags" not in df.columns:
            df["tags"] = [[] for _ in range(len(df))]

        # 1. Deduplication based on (title, company)
        df = df.drop_duplicates(subset=["title", "company"], keep="first").copy()
        dedup_count = initial_count - len(df)
        if dedup_count > 0:
            logger.info(f"Removed {dedup_count} duplicate records.")

        # 2. Text standardization & whitespace trimming
        text_cols = ["title", "company", "location", "employment_type", "description"]
        for col in text_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).str.strip()

        # 3. Parse Salary fields
        salary_parsed = df["salary_raw"].apply(cls.parse_salary)
        df["min_salary"] = [s[0] for s in salary_parsed]
        df["max_salary"] = [s[1] for s in salary_parsed]
        df["avg_salary"] = [s[2] for s in salary_parsed]
        df["currency"] = [s[3] for s in salary_parsed]

        # 4. Standardize Location category
        df["location_type"] = df["location"].apply(cls.normalize_location)

        # 5. Extract target skills from tags and description
        def extract_skills(row) -> List[str]:
            found_skills = set()
            tags = row.get("tags", [])
            if isinstance(tags, list):
                for t in tags:
                    if t in TARGET_SKILLS:
                        found_skills.add(t)

            desc = str(row.get("description", "")).lower()
            for skill in TARGET_SKILLS:
                pattern = r"\b" + re.escape(skill.lower()) + r"\b"
                if re.search(pattern, desc):
                    found_skills.add(skill)

            return sorted(list(found_skills))

        df["matched_skills"] = df.apply(extract_skills, axis=1)
        df["skills_count"] = df["matched_skills"].apply(len)
        df["skills_str"] = df["matched_skills"].apply(lambda s: ", ".join(s))

        # 6. Standardize date posted
        def clean_date(date_val):
            try:
                return pd.to_datetime(date_val).strftime("%Y-%m-%d")
            except Exception:
                return datetime.utcnow().strftime("%Y-%m-%d")

        df["posted_date"] = df["posted_date"].apply(clean_date)

        logger.info(f"Cleaning complete. Processed {len(df)} unique records.")
        return df

    @classmethod
    def save_processed_data(cls, df: pd.DataFrame) -> str:
        """Saves cleaned DataFrame to processed data directory in Parquet or CSV."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_path = PROCESSED_DATA_DIR / f"cleaned_jobs_{timestamp}.csv"
        df.to_csv(csv_path, index=False, encoding="utf-8")
        logger.info(f"Saved processed data to {csv_path}")
        return str(csv_path)
