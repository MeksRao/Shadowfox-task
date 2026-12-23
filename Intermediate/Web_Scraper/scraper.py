"""Collect quotes, authors, and tags from the Quotes to Scrape demo site."""

from __future__ import annotations

import argparse
import csv
import time
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


DEFAULT_URL = "https://quotes.toscrape.com/"
FIELDS = ["quote", "author", "tags"]


def scrape_quotes(start_url: str) -> list[dict[str, str]]:
    """Scrape quote cards from each page, following the site's next link."""
    session = requests.Session()
    session.headers.update({"User-Agent": "ShadowfoxLearningScraper/1.0 (educational project)"})
    records: list[dict[str, str]] = []
    next_url: str | None = start_url

    while next_url:
        response = session.get(next_url, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        for card in soup.select(".quote"):
            quote = card.select_one(".text")
            author = card.select_one(".author")
            if quote is None or author is None:
                continue
            tags = [tag.get_text(strip=True) for tag in card.select(".tags .tag")]
            records.append({
                "quote": quote.get_text(strip=True).strip("“”\""),
                "author": author.get_text(strip=True),
                "tags": "; ".join(tags),
            })

        next_link = soup.select_one("li.next a")
        next_url = urljoin(response.url, next_link["href"]) if next_link else None
        if next_url:
            time.sleep(0.2)

    return records


def save_csv(records: list[dict[str, str]], output_path: Path) -> None:
    """Write quote records to a UTF-8 CSV file."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)


def main() -> int:
    parser = argparse.ArgumentParser(description="Scrape quotes from Quotes to Scrape.")
    parser.add_argument("--url", default=DEFAULT_URL, help="Starting page URL")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("scraped_data.csv"),
        help="CSV output path (default: scraped_data.csv beside this script)",
    )
    args = parser.parse_args()

    try:
        records = scrape_quotes(args.url)
        if not records:
            print("No quotes were found. Check that the page layout has not changed.")
            return 1
        save_csv(records, args.output)
    except requests.exceptions.RequestException as error:
        print(f"Website request failed: {error}")
        return 1
    except OSError as error:
        print(f"Could not write the CSV file: {error}")
        return 1

    print(f"Saved {len(records)} quotes to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
