"""Fetching and parsing schedule pages."""
from typing import List, Dict
from bs4 import BeautifulSoup
import requests
from dateutil import parser as dateparser
import pytz


def fetch_schedule_html(session: requests.Session, schedule_url: str) -> str:
    resp = session.get(schedule_url)
    resp.raise_for_status()
    return resp.text


def parse_shifts(html: str, tz: str = "UTC") -> List[Dict]:
    """Parse shifts from schedule HTML.

    Returns list of dicts with keys: start (datetime), end (datetime), title (str).
    This implementation is a placeholder and should be adapted to the site's HTML.
    """
    soup = BeautifulSoup(html, "lxml")

    # Heuristic: find rows of shifts in a table or list
    shifts = []
    tzinfo = pytz.timezone(tz)

    # Example: find elements with class 'shift' - adapt to real site
    for el in soup.select(".shift"):
        text = el.get_text(" ", strip=True)
        # naive parse: expect "start - end | title"
        parts = text.split("|")
        times = parts[0].strip()
        title = parts[1].strip() if len(parts) > 1 else ""
        if "-" in times:
            start_s, end_s = [p.strip() for p in times.split("-", 1)]
            start = dateparser.parse(start_s)
            end = dateparser.parse(end_s)
            # localize if naive
            if start.tzinfo is None:
                start = tzinfo.localize(start)
            if end.tzinfo is None:
                end = tzinfo.localize(end)
            shifts.append({"start": start, "end": end, "title": title})

    return shifts


def format_shifts_iso(shifts: List[Dict]) -> str:
    """Format shifts as lines: ISO_START ISO_END per requirement."""
    lines = []
    for s in shifts:
        start_iso = s["start"].isoformat()
        end_iso = s["end"].isoformat()
        lines.append(f"{start_iso} {end_iso}")
    return "\n".join(lines)
