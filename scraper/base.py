"""
Base Web Scraper module.
Handles HTTP requests, session management, exponential backoff, and polite rate-limiting.
"""

import time
import requests
from typing import Optional
from config import DEFAULT_HEADERS, REQUEST_TIMEOUT, MAX_RETRIES, BACKOFF_FACTOR, RATE_LIMIT_DELAY
from logger import logger

class BaseScraper:
    """Base class for robust web scrapers with retry logic and polite throttling."""

    def __init__(self, headers: Optional[dict] = None, timeout: int = REQUEST_TIMEOUT):
        self.session = requests.Session()
        self.session.headers.update(headers or DEFAULT_HEADERS)
        self.timeout = timeout
        self.last_request_time = 0.0

    def _throttle(self) -> None:
        """Enforces polite delay between consecutive requests."""
        elapsed = time.time() - self.last_request_time
        if elapsed < RATE_LIMIT_DELAY:
            time.sleep(RATE_LIMIT_DELAY - elapsed)
        self.last_request_time = time.time()

    def fetch_url(self, url: str) -> Optional[str]:
        """
        Fetches an HTML page or API endpoint with automatic retry and exponential backoff.
        
        Args:
            url: Target URL to scrape.
            
        Returns:
            HTML text content, or None if the request failed after max retries.
        """
        self._throttle()
        for attempt in range(1, MAX_RETRIES + 1):
            try:
                logger.info(f"Fetching URL (attempt {attempt}/{MAX_RETRIES}): {url}")
                response = self.session.get(url, timeout=self.timeout)
                response.raise_for_status()
                return response.text
            except requests.exceptions.RequestException as e:
                logger.warning(f"Request failed for {url} (attempt {attempt}): {e}")
                if attempt == MAX_RETRIES:
                    logger.error(f"Failed to fetch {url} after {MAX_RETRIES} attempts.")
                    return None
                sleep_duration = BACKOFF_FACTOR ** attempt
                time.sleep(sleep_duration)
        return None
