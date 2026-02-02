from crawler.base_crawler import BaseCrawler
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import urllib.parse


class FastPeopleSearchCrawler(BaseCrawler):
    def __init__(self, headless=True):
        super().__init__(headless=headless)

    def build_search_url(self, user):
        name = f"{user['firstname']} {user['lastname']}"
        city = user.get("city", "")
        state = user.get("state", "")

        query = f"{name} {city} {state}"
        encoded = urllib.parse.quote(query)

        return f"https://www.fastpeoplesearch.com/name/{encoded}"

    def crawl(self, user):
        result = {
            "site": "fastpeoplesearch",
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
            # Name (top visible)
            result["data"]["name"] = self.driver.find_element(
                By.TAG_NAME, "h1"
            ).text

            # Try to grab first visible result card (if exists)
            cards = self.driver.find_elements(By.CLASS_NAME, "card")

            if cards:
                result["data"]["raw_text"] = cards[0].text
                result["status"] = "success"
            else:
                result["status"] = "no_results"

        except NoSuchElementException:
            result["status"] = "no_data"

        self.close()
        return result
