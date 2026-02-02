# database/insert_from_json.py

import json
from database.db_handler import DBHandler

JSON_FILE = "output/results.json"


def insert_results_from_json():
    db = DBHandler()

    with open(JSON_FILE, "r", encoding="utf-8") as f:
        all_results = json.load(f)

    for entry in all_results:
        user = entry["input_user"]

        for site_result in entry["results"]:
            db.insert_result(user, site_result)

    db.close()
    print("JSON data inserted into MySQL successfully")


if __name__ == "__main__":
    insert_results_from_json()
