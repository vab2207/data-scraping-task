# database/db_handler.py

import mysql.connector
import json
from config.db_config import DB_CONFIG


class DBHandler:
    def __init__(self):
        self.conn = mysql.connector.connect(**DB_CONFIG)
        self.cursor = self.conn.cursor()

    def insert_result(self, user, site_result):
        query = """
        INSERT INTO crawl_results_v2
        (
            firstname, lastname, address, city, state, zipcode, date_of_birth,
            site, status, data
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            user.get("firstname"),
            user.get("lastname"),
            user.get("address"),
            user.get("city"),
            user.get("state"),
            user.get("zipcode"),
            str(user.get("date_of_birth")),

            site_result.get("site"),
            site_result.get("status"),
            json.dumps(site_result.get("data"))
        )

        self.cursor.execute(query, values)
        self.conn.commit()

    def close(self):
        self.cursor.close()
        self.conn.close()
