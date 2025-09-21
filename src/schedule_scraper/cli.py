"""CLI entrypoint for schedule_scraper."""
import os
from dotenv import load_dotenv
from schedule_scraper import auth, scraper, emailer


def main():
    load_dotenv()
    login_url = os.getenv("WORK_SITE_LOGIN_URL")
    schedule_url = os.getenv("WORK_SITE_SCHEDULE_URL")
    username = os.getenv("USERNAME")
    password = os.getenv("PASSWORD")
    security = os.getenv("SECURITY_ANSWER")

    gmail_user = os.getenv("GMAIL_USER")
    gmail_app_password = os.getenv("GMAIL_APP_PASSWORD")
    recipient = os.getenv("RECIPIENT_EMAIL")
    tz = os.getenv("TIMEZONE", "UTC")

    if not all([login_url, schedule_url, username, password, security, gmail_user, gmail_app_password, recipient]):
        print("Missing required env vars. Copy .env.example to .env and fill in values.")
        return 2

    session = auth.create_session(login_url, username, password, security)
    html = scraper.fetch_schedule_html(session, schedule_url)
    shifts = scraper.parse_shifts(html, tz)
    body = scraper.format_shifts_iso(shifts)

    subject = "Your Schedule"
    emailer.send_schedule_via_gmail(gmail_user, gmail_app_password, recipient, subject, body)


if __name__ == "__main__":
    raise SystemExit(main())
