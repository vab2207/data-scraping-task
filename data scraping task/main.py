import os
import csv
import mysql.connector
import requests
from bs4 import BeautifulSoup
import json


# ---------------- DATABASE INSERT ----------------

def insert_profiles(data):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="enriching"
    )
    cursor = conn.cursor()

    query = """
        INSERT IGNORE INTO profiles (first_name, last_name, zip_code)
        VALUES (%s, %s, %s)
    """

    for item in data:
        cursor.execute(query, (
            item.get("first_name"),
            item.get("last_name"),
            item.get("zip_code")
        ))

    conn.commit()
    conn.close()


def insert_scrape_metadata(source):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="enriching"
    )
    cursor = conn.cursor()

    cursor.execute(
        "INSERT IGNORE INTO scrape_metadata (source) VALUES (%s)",
        (source,)
    )

    conn.commit()
    conn.close()


# ---------------- CSV INPUT ----------------

def read_csv_input():
    people = []

    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, '..', 'input', 'people.csv')

    with open(csv_path, newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row.get("first_name") and row.get("last_name"):
                people.append({
                    "first_name": row.get("first_name"),
                    "last_name": row.get("last_name"),
                    "zip_code": row.get("zip_code")
                })

    return people


# ---------------- WEBSITE SCRAPING ----------------

# Website 1: Quotes

def scrape_quotes_site():
    url = "https://quotes.toscrape.com/"
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("span", class_="text")
    authors = soup.find_all("small", class_="author")

    extracted = []

    for i in range(min(3, len(authors))):
        names = authors[i].text.split()
        extracted.append({
            "first_name": names[0],
            "last_name": names[-1] if len(names) > 1 else "",
            "zip_code": None
        })

    return {
        "source": "quotes.toscrape.com",
        "data": extracted
    }


# Website 2: Books

def scrape_books_site():
    url = "https://books.toscrape.com/"
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    extracted = []

    for book in books[:3]:
        title = book.h3.a["title"]
        words = title.split()

        extracted.append({
            "first_name": words[0],
            "last_name": words[1] if len(words) > 1 else "",
            "zip_code": None
        })

    return {
        "source": "books.toscrape.com",
        "data": extracted
    }


# ---------------- JSON EXPORT ----------------

def export_to_json():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="mysql",
        database="enriching"
    )
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM profiles")
    rows = cursor.fetchall()

    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(base_dir, '..', 'output', 'results.json')

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(rows, f, indent=4)

    conn.close()


# ---------------- MAIN PIPELINE ----------------

def main():
    print("Starting full data enrichment pipeline...")

    # CSV input
    csv_data = read_csv_input()
    insert_profiles(csv_data)
    print("CSV data processed")

    # Website 1
    quotes = scrape_quotes_site()
    insert_profiles(quotes["data"])
    insert_scrape_metadata(quotes["source"])
    print("Quotes website scraped")

    # Website 2
    books = scrape_books_site()
    insert_profiles(books["data"])
    insert_scrape_metadata(books["source"])
    print("Books website scraped")

    # Export
    export_to_json()
    print("JSON output generated")

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    main()
