from crawler.base_crawler import BaseCrawler
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import urllib.parse


class InteliusCrawler(BaseCrawler):
    def __init__(self, headless=True):
        super().__init__(headless=headless)

    def build_search_url(self, user):
        name = f"{user['firstname']} {user['lastname']}"
        city = user.get("city", "")
        state = user.get("state", "")

        query = f"{name} {city} {state}"
        encoded = urllib.parse.quote(query)

        # Intelius search entry
        return f"https://www.intelius.com/people-search/{encoded}/"

    def crawl(self, user):
        result = {
            "site": "intelius",
            "status": "failed",
            "data": {}
        }

        if not self.start():
            result["status"] = "browser_error"
            return result

        status = self.load_page(self.build_search_url(user))

        if status == "blocked":
            result["status"] = "blocked"
            self.close()
            return result

        try:
            # Very basic visible heading (if any)
            headings = self.driver.find_elements(By.TAG_NAME, "h1")
            if headings:
                result["data"]["page_title"] = headings[0].text
                result["status"] = "success"
            else:
                result["status"] = "no_results"

        except NoSuchElementException:
            result["status"] = "no_data"

        self.close()
        return result