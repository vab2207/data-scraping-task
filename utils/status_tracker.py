import time
import logging

# basic logger setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class BaseCrawler:
    def __init__(self, source_name):
        self.source = source_name

    def log_start(self):
        logging.info(f"Starting crawl for {self.source}")

    def log_blocked(self, reason="Blocked or restricted"):
        logging.warning(f"{self.source} blocked: {reason}")

    def log_success(self, count):
        logging.info(f"{self.source} crawl completed, records found: {count}")

    def sleep(self, seconds=2):
        time.sleep(seconds)
