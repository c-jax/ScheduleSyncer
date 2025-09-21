"""Email sender using Gmail SMTP."""
import smtplib
from email.message import EmailMessage
import os


def send_schedule_via_gmail(gmail_user: str, gmail_app_password: str, recipient: str, subject: str, body: str):
    msg = EmailMessage()
    msg["From"] = gmail_user
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP("smtp.gmail.com", 587) as s:
        s.starttls()
        s.login(gmail_user, gmail_app_password)
        s.send_message(msg)
