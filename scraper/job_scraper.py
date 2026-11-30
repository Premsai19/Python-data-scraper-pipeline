"""
Job Scraper implementation.
Extracts structured job posting records from raw HTML using BeautifulSoup.
"""

import json
from datetime import datetime
from typing import List, Dict, Any, Optional
from bs4 import BeautifulSoup
from config import RAW_DATA_DIR
from logger import logger
from scraper.base import BaseScraper
from scraper.mock_source import MOCK_JOB_LISTINGS_HTML

class JobScraper(BaseScraper):
    """Scrapes tech job listings with field extraction and raw archiving."""

    def parse_job_cards(self, html: str) -> List[Dict[str, Any]]:
        """
        Parses HTML document and extracts structured job records.
        
        Args:
            html: Raw HTML markup string.
            
        Returns:
            List of raw job dictionaries.
        """
        soup = BeautifulSoup(html, "html.parser")
        job_cards = soup.find_all("article", class_="job-card")
        scraped_records = []

        logger.info(f"Parsing HTML content: found {len(job_cards)} job cards.")

        for card in job_cards:
            try:
                # Job Title & Link
                title_elem = card.find("h2", class_="job-title")
                title = title_elem.get_text(strip=True) if title_elem else "Unknown Title"
                link_elem = title_elem.find("a") if title_elem else None
                url = link_elem["href"] if (link_elem and link_elem.has_attr("href")) else ""

                # Company & Location
                company_elem = card.find("span", class_="company-name")
                company = company_elem.get_text(strip=True) if company_elem else "Unknown Company"
                
                location_elem = card.find("span", class_="location")
                location = location_elem.get_text(strip=True) if location_elem else "Unspecified"

                # Salary & Employment Type
                salary_elem = card.find("span", class_="salary-tag")
                salary_raw = salary_elem.get_text(strip=True) if salary_elem else "Not Disclosed"

                emp_elem = card.find("span", class_="employment-type")
                employment_type = emp_elem.get_text(strip=True) if emp_elem else "Full-time"

                date_elem = card.find("span", class_="posted-date")
                date_posted = date_elem.get_text(strip=True) if date_elem else ""

                # Description
                desc_elem = card.find("p", class_="job-description")
                description = desc_elem.get_text(strip=True) if desc_elem else ""

                # Tags
                tags = [tag.get_text(strip=True) for tag in card.find_all("span", class_="tag")]

                record = {
                    "title": title,
                    "company": company,
                    "location": location,
                    "salary_raw": salary_raw,
                    "employment_type": employment_type,
                    "posted_date": date_posted,
                    "description": description,
                    "tags": tags,
                    "source_url": url,
                    "scraped_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
                }
                scraped_records.append(record)
            except Exception as e:
                logger.error(f"Error parsing job card: {e}")

        logger.info(f"Successfully extracted {len(scraped_records)} raw job records.")
        return scraped_records

    def scrape_from_source(self, target_url: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Scrapes job listings from a live URL or falls back to built-in mock source.
        
        Args:
            target_url: Optional URL. If None or fails, uses built-in mock HTML source.
            
        Returns:
            List of parsed raw job dictionaries.
        """
        html = None
        if target_url:
            html = self.fetch_url(target_url)

        if not html:
            logger.info("Using built-in offline mock HTML source for scraping.")
            html = MOCK_JOB_LISTINGS_HTML

        records = self.parse_job_cards(html)
        self.save_raw_data(records)
        return records

    def save_raw_data(self, records: List[Dict[str, Any]]) -> str:
        """Saves scraped raw data as a timestamped JSON file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = RAW_DATA_DIR / f"raw_jobs_{timestamp}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=2, ensure_ascii=False)
        logger.info(f"Archived raw records to {filename}")
        return str(filename)
