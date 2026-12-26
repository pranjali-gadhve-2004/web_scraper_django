import csv
import time
from pathlib import Path
from urllib.parse import urljoin
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

START_URL = "https://books.toscrape.com/catalogue/page-1.html"
BASE_URL = "https://books.toscrape.com/"
USER_AGENT = "LearningProjectScraper/1.0 (educational use)"


def robots_allows(url):
    # Read the site's robots.txt before scraping.
    robots_url = urljoin(BASE_URL, "robots.txt")
    parser = RobotFileParser()
    parser.set_url(robots_url)
    parser.read()
    return parser.can_fetch(USER_AGENT, url)


def scrape_books(max_pages=2, delay=1.0):
    results = []
    current_url = START_URL
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})

    for page_number in range(max_pages):
        if not robots_allows(current_url):
            raise PermissionError(f"robots.txt does not allow scraping: {current_url}")

        try:
            response = session.get(current_url, timeout=15)
            response.raise_for_status()
        except requests.RequestException as error:
            raise RuntimeError(f"Could not load page {current_url}: {error}") from error

        soup = BeautifulSoup(response.text, "html.parser")
        book_items = soup.select("article.product_pod")

        for book in book_items:
            title_tag = book.select_one("h3 a")
            price_tag = book.select_one(".price_color")
            rating_tag = book.select_one("p.star-rating")
            availability_tag = book.select_one(".availability")
            relative_url = title_tag.get("href", "") if title_tag else ""

            rating = "Not available"
            if rating_tag:
                classes = rating_tag.get("class", [])
                rating = next((item for item in classes if item != "star-rating"), "Not available")

            results.append({
                "title": title_tag.get("title", title_tag.get_text(strip=True)) if title_tag else "Not available",
                "price": price_tag.get_text(strip=True) if price_tag else "Not available",
                "rating": rating,
                "url": urljoin(current_url, relative_url) if relative_url else "Not available",
                "availability": availability_tag.get_text(" ", strip=True) if availability_tag else "Not available",
            })

        next_link = soup.select_one("li.next a")
        if not next_link or not next_link.get("href"):
            break

        current_url = urljoin(current_url, next_link["href"])
        if page_number < max_pages - 1:
            time.sleep(delay)

    return results


def save_to_csv(rows, file_path):
    columns = ["title", "price", "rating", "url", "availability"]
    with open(file_path, "w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
