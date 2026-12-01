# Project 04 – Web Scraper for Headlines & Quotes

A command-line Python project that collects news headlines and quotes from public practice websites and stores the results in CSV files.

## Features

- Scrape headline titles and links from [Hacker News](https://news.ycombinator.com/).
- Scrape quotes, authors, and tags from [Quotes to Scrape](https://quotes.toscrape.com/).
- Save collected data into `headlines.csv` and `quotes.csv`.
- Handle common HTTP/network errors and file-writing errors.
- Use a simple interactive command-line menu.

## Technologies

- Python 3.9+
- Requests
- Beautiful Soup 4
- CSV module (Python standard library)

## Project structure

```text
project_04_web_scraper/
├── main.py
├── scraper.py
├── requirements.txt
├── headlines.csv
├── quotes.csv
└── README.md
```

## Setup

1. Open this folder in VS Code.
2. Create and activate a virtual environment (recommended):

   **Windows PowerShell**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the project

```bash
python main.py
```

Choose an option from the menu:

1. Scrape news headlines
2. Scrape quotes and authors
3. Scrape both
4. Exit

The CSV files are saved in the project folder. Each new scrape replaces the previous contents of its corresponding CSV file.

## CSV output

- `headlines.csv`: `headline`, `url`
- `quotes.csv`: `quote`, `author`, `tags`

The CSV files initially contain only their headers. Run the scraper from the menu to populate them.

## Important notes

- An internet connection is required.
- Website HTML and CSS selectors can change. If a site changes its layout, the selectors in `scraper.py` may need updating.
- This project uses public practice/news pages for learning. Check a website's terms of service and `robots.txt`, make requests responsibly, and do not overload websites.
- The project does not bypass logins, paywalls, CAPTCHAs, or access controls.

## Learning outcomes

- Sending HTTP requests with `requests`
- Parsing HTML with Beautiful Soup
- Finding elements with CSS selectors
- Handling request and file errors
- Writing structured data to CSV
- Organizing a Python project into modules
