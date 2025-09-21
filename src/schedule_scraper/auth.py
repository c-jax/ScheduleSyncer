"""Authentication utilities for the schedule scraper.

This module provides a `create_session` function that returns an authenticated
`requests.Session`. The actual form field names and any extra steps must be
updated to match the real site's login form.
"""
from typing import Dict
import requests


def create_session(login_url: str, username: str, password: str, security_answer: str, form_fields: Dict[str, str] = None) -> requests.Session:
    """Create and return an authenticated requests.Session.

    form_fields: optional mapping of expected form field names. If not provided,
    sensible defaults will be used but likely must be adapted.
    """
    s = requests.Session()

    # Default form field mapping - change as needed
    defaults = {
        "username_field": "username",
        "password_field": "password",
        "security_field": "security_answer",
    }
    fields = {**defaults, **(form_fields or {})}

    payload = {
        fields["username_field"]: username,
        fields["password_field"]: password,
        fields["security_field"]: security_answer,
    }

    # Simple POST to login endpoint - adapt headers/csrf handling as needed
    resp = s.post(login_url, data=payload)
    resp.raise_for_status()

    return s
