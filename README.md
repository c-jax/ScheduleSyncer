Schedule Syncer

A small Python tool to scrape scheduled shifts from a workplace website and email them to yourself in an ISO 8601 formatted list.

Features
- Login using username, password, and security question answer (configurable)
- Scrape schedule HTML and parse shifts
- Send schedule via Gmail SMTP

Quick start
1. Copy `.env.example` to `.env` and fill credentials.
2. Install dependencies: `pip install -r requirements.txt`
3. Run: `python -m schedule_scraper.cli`

Notes
- If the site requires JavaScript-heavy interactions, we'll fallback to Selenium; currently this uses requests + BeautifulSoup.
- Keep credentials secret; prefer application-specific passwords for Gmail.
