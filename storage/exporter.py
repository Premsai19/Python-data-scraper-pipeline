"""
Data Exporter Module.
Exports cleaned datasets to CSV, JSON, and SQLite formats.
"""

from datetime import datetime
from pathlib import Path
from typing import Dict, Any
import pandas as pd
from config import EXPORTS_DIR
from logger import logger
from storage.database import DatabaseManager

class DataExporter:
    """Manages multi-format exports for data pipelines."""

    def __init__(self, db_manager: DatabaseManager = None):
        self.db = db_manager or DatabaseManager()

    def export_csv(self, df: pd.DataFrame, custom_name: str = None) -> Path:
        """Exports DataFrame to timestamped CSV file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = custom_name or f"jobs_export_{timestamp}.csv"
        path = EXPORTS_DIR / filename
        df.to_csv(path, index=False, encoding="utf-8")
        logger.info(f"Exported CSV to {path}")
        return path

    def export_json(self, df: pd.DataFrame, custom_name: str = None) -> Path:
        """Exports DataFrame to structured JSON file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = custom_name or f"jobs_export_{timestamp}.json"
        path = EXPORTS_DIR / filename
        # Ensure list columns serialize cleanly
        records = df.to_dict(orient="records")
        import json
        with open(path, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=2, ensure_ascii=False)
        logger.info(f"Exported JSON to {path}")
        return path

    def export_sqlite(self, df: pd.DataFrame) -> int:
        """Persists DataFrame records into the SQLite database."""
        return self.db.insert_jobs(df)

    def export_all(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Executes all automated exports (CSV, JSON, SQLite).
        
        Returns:
            Dictionary containing export paths and DB row count.
        """
        if df.empty:
            logger.warning("Empty DataFrame provided to export_all.")
            return {}

        csv_path = self.export_csv(df)
        json_path = self.export_json(df)
        rows_saved = self.export_sqlite(df)

        summary = {
            "csv_path": str(csv_path),
            "json_path": str(json_path),
            "db_path": str(self.db.db_path),
            "records_count": len(df),
            "db_rows_upserted": rows_saved
        }
        logger.info(f"Export pipeline completed: {summary}")
        return summary
