from selenium.common.exceptions import TimeoutException
from selenium_utils import get_driver
from .base_crawler import BaseCrawler
import time

class WhitepagesCrawler(BaseCrawler):
    def __init__(self):
        super().__init__("whitepages.com")

    def crawl(self, users):
        self.log_start()
        results = []

        driver = get_driver(headless=True)

        try:
            driver.get("https://www.whitepages.com")
            time.sleep(5)

            # Check for captcha or blocking
            page_source = driver.page_source.lower()
            if "captcha" in page_source or "verify" in page_source:
                self.log_blocked("Captcha detected via Selenium")
                return results

            # If page loads, we stop here safely
            self.log_blocked("No public profile data accessible without search")

        except Exception as e:
            self.log_blocked(str(e))
        finally:
            driver.quit()

        self.log_success(len(results))
        return results
