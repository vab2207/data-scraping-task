# crawler/base_crawler.py

import time
from selenium.common.exceptions import TimeoutException, WebDriverException
from config.selenium_config import get_chrome_driver


class BaseCrawler:
    def __init__(self, headless=True):
        self.headless = headless
        self.driver = None

    def start(self):
        """Start selenium driver"""
        try:
            self.driver = get_chrome_driver(headless=self.headless)
            return True
        except WebDriverException as e:
            print(f"[ERROR] Browser start failed: {e}")
            return False

    def load_page(self, url):
        """
        Loads a page safely
        Returns:
            status (str): success | blocked | error
        """
        try:
            self.driver.get(url)
            time.sleep(3)

            if self.is_blocked():
                return "blocked"

            return "success"

        except TimeoutException:
            print("[ERROR] Page load timeout")
            return "error"

        except WebDriverException as e:
            print(f"[ERROR] WebDriver issue: {e}")
            return "error"

    def is_blocked(self):
        """
        Basic block / captcha detection
        """
        page_source = self.driver.page_source.lower()

        block_keywords = [
            "captcha",
            "verify you are human",
            "unusual traffic",
            "access denied",
            "blocked"
        ]

        for keyword in block_keywords:
            if keyword in page_source:
                return True

        return False

    def close(self):
        """Close browser safely"""
        if self.driver:
            self.driver.quit()
            self.driver = None
