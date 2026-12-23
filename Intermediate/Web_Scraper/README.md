# Intermediate Task 1: Web Scraper

This project collects quote text, author names, and tags from the educational
[Quotes to Scrape](https://quotes.toscrape.com/) demo site. It follows the
site's “Next” link and saves the records to a UTF-8 CSV file.

## Requirements

- Python 3.10 or newer
- `requests`
- `beautifulsoup4`

Install the libraries from this folder:

```bash
python3 -m pip install -r requirements.txt
```

## Run

```bash
python3 scraper.py
```

By default, the scraper writes `scraped_data.csv` beside `scraper.py`. You can
choose another destination with `--output`, or another starting page with
`--url`:

```bash
python3 scraper.py --output data/quotes.csv
```

The scraper uses a request timeout, checks HTTP status codes, reports network
and file errors, and waits briefly between paginated requests.
