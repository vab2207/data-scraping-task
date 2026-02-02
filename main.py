import json
import os

from utils.excel_reader import read_users_from_excel
from crawler.fastpeoplesearch import FastPeopleSearchCrawler
from crawler.intelius import InteliusCrawler
from crawler.whitepages import WhitepagesCrawler


OUTPUT_FILE = "output/results.json"


def save_results(results):
    os.makedirs("output", exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)


if __name__ == "__main__":
    # LIMIT USERS FOR TESTING
    users = read_users_from_excel("input/TEST_USERS.xlsx")[:5]

    all_results = []

    fps = FastPeopleSearchCrawler(headless=True)
    intelius = InteliusCrawler(headless=True)
    whitepages = WhitepagesCrawler(headless=True)

    for idx, user in enumerate(users, start=1):
        print(f"\nProcessing user {idx}/{len(users)}")

        # ✅ DEFINE user_result BEFORE USING IT
        user_result = {
            "input_user": user,
            "results": []
        }

        print("  → FastPeopleSearch")
        user_result["results"].append(fps.crawl(user))

        print("  → Intelius")
        user_result["results"].append(intelius.crawl(user))

        print("  → Whitepages")
        user_result["results"].append(whitepages.crawl(user))

        all_results.append(user_result)

    save_results(all_results)
    print("\nResults saved to output/results.json")
