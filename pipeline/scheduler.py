"""
Pipeline Scheduler Module.
Automates recurring execution of the web scraper, data cleaner, exporter, and report generator.
"""

import time
import schedule
from logger import logger
from config import DEFAULT_SCHEDULE_INTERVAL_MINUTES
from scraper.job_scraper import JobScraper
from pipeline.cleaner import DataCleaner
from storage.exporter import DataExporter
from reports.visual_report import ReportGenerator

def run_pipeline_cycle(target_url: str = None) -> None:
    """Executes a single cycle of the end-to-end data pipeline."""
    logger.info("=" * 60)
    logger.info("STARTING AUTOMATED DATA PIPELINE CYCLE")
    logger.info("=" * 60)

    try:
        # Step 1: Scrape
        scraper = JobScraper()
        raw_records = scraper.scrape_from_source(target_url=target_url)

        # Step 2: Clean & Normalize
        df_cleaned = DataCleaner.clean_jobs(raw_records)
        DataCleaner.save_processed_data(df_cleaned)

        # Step 3: Export to CSV, JSON, SQLite
        exporter = DataExporter()
        exports = exporter.export_all(df_cleaned)

        # Step 4: Generate HTML Report
        report_path = ReportGenerator.generate_dashboard(df_cleaned)

        logger.info("=" * 60)
        logger.info("DATA PIPELINE CYCLE COMPLETED SUCCESSFULLY")
        logger.info(f"Report: {report_path}")
        logger.info(f"Database: {exports.get('db_path')}")
        logger.info(f"Processed: {len(df_cleaned)} records")
        logger.info("=" * 60)

    except Exception as e:
        logger.error(f"Pipeline cycle failed with error: {e}", exc_info=True)

def start_scheduler(interval_minutes: int = DEFAULT_SCHEDULE_INTERVAL_MINUTES, target_url: str = None) -> None:
    """
    Schedules and runs the data pipeline periodically.
    
    Args:
        interval_minutes: Minutes between executions.
        target_url: Target URL or None for mock source.
    """
    logger.info(f"Starting recurring pipeline scheduler (Interval: every {interval_minutes} minutes).")
    
    # Run immediate initial cycle
    run_pipeline_cycle(target_url)

    # Schedule subsequent runs
    schedule.every(interval_minutes).minutes.do(run_pipeline_cycle, target_url=target_url)

    logger.info("Scheduler active. Press Ctrl+C to terminate.")
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Scheduler stopped by user.")
