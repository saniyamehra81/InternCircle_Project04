import csv
from pathlib import Path
from typing import Dict, List, Optional

import requests
from bs4 import BeautifulSoup
from requests.exceptions import RequestException


HEADLINES_URL = "https://news.ycombinator.com/"
QUOTES_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (compatible; LearningPythonWebScraper/1.0; "
        "+https://example.com)"
    )
}
TIMEOUT = 15


def fetch_soup(url: str) -> Optional[BeautifulSoup]:
    """Download a webpage and return its parsed HTML."""
    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=TIMEOUT,
        )
        response.raise_for_status()
        return BeautifulSoup(response.text, "html.parser")
    except RequestException as error:
        print(f"Request error while accessing {url}: {error}")
    except (ValueError, TypeError) as error:
        print(f"Could not parse the response from {url}: {error}")

    return None


def scrape_headlines() -> List[Dict[str, str]]:
    """Collect headline titles and links from Hacker News."""
    soup = fetch_soup(HEADLINES_URL)
    if soup is None:
        return []

    results = []
    for link in soup.select("span.titleline > a"):
        title = link.get_text(" ", strip=True)
        href = link.get("href", "").strip()

        if title and href:
            results.append({
                "headline": title,
                "url": href,
            })

    return results


def scrape_quotes() -> List[Dict[str, str]]:
    """Collect quotes, authors, and tags from Quotes to Scrape."""
    soup = fetch_soup(QUOTES_URL)
    if soup is None:
        return []

    results = []
    for quote_card in soup.select("div.quote"):
        quote_element = quote_card.select_one("span.text")
        author_element = quote_card.select_one("small.author")

        if not quote_element or not author_element:
            continue

        tags = [
            tag.get_text(strip=True)
            for tag in quote_card.select("div.tags a.tag")
        ]

        results.append({
            "quote": quote_element.get_text(" ", strip=True),
            "author": author_element.get_text(" ", strip=True),
            "tags": ", ".join(tags),
        })

    return results


def save_to_csv(
    data: List[Dict[str, str]],
    filename: str,
    fieldnames: List[str],
) -> None:
    """Save scraped records to a CSV file, replacing its previous contents."""
    if not data:
        print("There is no data to save.")
        return

    output_path = Path(__file__).resolve().parent / filename

    try:
        with output_path.open("w", newline="", encoding="utf-8-sig") as csv_file:
            writer = csv.DictWriter(
                csv_file,
                fieldnames=fieldnames,
                extrasaction="ignore",
            )
            writer.writeheader()
            writer.writerows(data)
    except OSError as error:
        print(f"Could not write {filename}: {error}")
