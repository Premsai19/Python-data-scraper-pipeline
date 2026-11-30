"""
Main Command Line Interface and Pipeline Controller.
Provides interactive CLI, flag-based execution, and demo runner for the Python Developer Pipeline.
"""

import sys
import argparse
from pathlib import Path
from logger import logger
from scraper.job_scraper import JobScraper
from pipeline.cleaner import DataCleaner
from pipeline.analyzer import MarketAnalyzer
from pipeline.scheduler import run_pipeline_cycle, start_scheduler
from storage.exporter import DataExporter
from reports.visual_report import ReportGenerator

BANNER = """
====================================================================
   PYTHON DEVELOPER DATA PIPELINE & WEB SCRAPER
   - Automated Scraping, Cleaning, Analytics, Storage & Reports -
====================================================================
"""

def print_kpis(kpis: dict) -> None:
    """Prints a styled KPI summary to console."""
    print("\n" + "-" * 50)
    print("           MARKET INTELLIGENCE SUMMARY")
    print("-" * 50)
    print(f" Total Jobs Analyzed    : {kpis['total_jobs']}")
    print(f" Average Salary (USD)   : ${kpis['avg_salary']:,.2f}")
    print(f" Median Salary (USD)    : ${kpis['median_salary']:,.2f}")
    print(f" Remote Job Share       : {kpis['remote_percentage']}%")
    print(f" Top In-Demand Skill    : {kpis['top_skill']}")
    print("-" * 50 + "\n")

def run_interactive_menu():
    """Runs interactive console menu for easy testing and exploration."""
    print(BANNER)
    while True:
        print("\nSelect an action:")
        print("  1. Run Full End-to-End Pipeline (Scrape -> Clean -> Export -> Report)")
        print("  2. Scrape Jobs Only (Mock or URL)")
        print("  3. Clean & Analyze Existing Data")
        print("  4. Generate Visual HTML Dashboard")
        print("  5. Start Automated Recurring Scheduler")
        print("  6. Exit")
        
        choice = input("\nEnter choice [1-6]: ").strip()
        
        if choice == "1":
            print("\nExecuting complete pipeline cycle...")
            run_pipeline_cycle()
        elif choice == "2":
            url = input("Enter target URL (or press Enter for built-in mock source): ").strip()
            scraper = JobScraper()
            records = scraper.scrape_from_source(target_url=url if url else None)
            print(f"\n[OK] Scraped {len(records)} raw job records.")
        elif choice == "3":
            scraper = JobScraper()
            records = scraper.scrape_from_source()
            df = DataCleaner.clean_jobs(records)
            kpis = MarketAnalyzer.generate_kpis(df)
            print_kpis(kpis)
        elif choice == "4":
            scraper = JobScraper()
            records = scraper.scrape_from_source()
            df = DataCleaner.clean_jobs(records)
            report_path = ReportGenerator.generate_dashboard(df)
            print(f"\n[OK] Dashboard generated at: {report_path}")
        elif choice == "5":
            minutes = input("Enter interval in minutes [default: 60]: ").strip()
            interval = int(minutes) if minutes.isdigit() else 60
            start_scheduler(interval_minutes=interval)
        elif choice == "6":
            print("\nExiting. Happy coding!")
            break
        else:
            print("Invalid choice, please select 1-6.")

def main():
    parser = argparse.ArgumentParser(
        description="Python Developer Market Scraper & Data Pipeline CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --all                 Run complete pipeline cycle
  python main.py --report              Generate visual HTML dashboard
  python main.py --schedule 30         Run automated pipeline every 30 minutes
  python main.py                       Launch interactive menu
        """
    )
    parser.add_argument("--all", action="store_true", help="Execute complete pipeline cycle")
    parser.add_argument("--scrape", action="store_true", help="Scrape jobs from source")
    parser.add_argument("--url", type=str, help="Target URL for scraping")
    parser.add_argument("--clean", action="store_true", help="Clean scraped data")
    parser.add_argument("--report", action="store_true", help="Generate HTML dashboard")
    parser.add_argument("--schedule", type=int, metavar="MINUTES", help="Run scheduled pipeline every N minutes")

    args = parser.parse_args()

    # If no flags provided, launch interactive menu
    if len(sys.argv) == 1:
        run_interactive_menu()
        return

    print(BANNER)
    if args.schedule:
        start_scheduler(interval_minutes=args.schedule, target_url=args.url)
    elif args.all:
        run_pipeline_cycle(target_url=args.url)
    elif args.scrape:
        scraper = JobScraper()
        records = scraper.scrape_from_source(target_url=args.url)
        print(f"Scraped {len(records)} records.")
    elif args.clean:
        scraper = JobScraper()
        records = scraper.scrape_from_source(target_url=args.url)
        df = DataCleaner.clean_jobs(records)
        kpis = MarketAnalyzer.generate_kpis(df)
        print_kpis(kpis)
    elif args.report:
        scraper = JobScraper()
        records = scraper.scrape_from_source(target_url=args.url)
        df = DataCleaner.clean_jobs(records)
        path = ReportGenerator.generate_dashboard(df)
        print(f"Report created at: {path}")

if __name__ == "__main__":
    main()
