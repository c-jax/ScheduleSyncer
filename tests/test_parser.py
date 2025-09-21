from schedule_scraper import scraper
from datetime import datetime
import pytz


def test_format_shifts_iso():
    tz = pytz.timezone("UTC")
    shifts = [{"start": tz.localize(datetime(2025,9,21,9,0)), "end": tz.localize(datetime(2025,9,21,17,0)), "title": "Shift"}]
    out = scraper.format_shifts_iso(shifts)
    assert out.strip() == "2025-09-21T09:00:00+00:00 2025-09-21T17:00:00+00:00"
