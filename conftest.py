"""Shared pytest fixtures.

Loads configuration from `.env` so tests never hardcode URLs or credentials.
`pytest-playwright` already provides the `page` fixture; we add `base_url`,
`credentials`, and a wider default viewport on top.
"""
import os

import pytest
from dotenv import load_dotenv

from pages.home_page import HomePage
from pages.signin_page import SignInPage

# Load .env from the project root into environment variables.
load_dotenv()


@pytest.fixture(scope="session")
def base_url() -> str:
    """Base URL of the app under test (from BASE_URL in .env)."""
    return os.getenv("BASE_URL", "https://dev-app.vlm.run")


@pytest.fixture
def credentials() -> dict:
    """UI login credentials (from .env)."""
    email = os.getenv("VLM_EMAIL")
    password = os.getenv("VLM_PASSWORD")
    if not email or not password:
        raise RuntimeError(
            "VLM_EMAIL / VLM_PASSWORD are not set. Copy .env.example to .env and fill them in."
        )
    return {"email": email, "password": password}


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Run every test in a Full HD viewport (matches the JS suite)."""
    return {**browser_context_args, "viewport": {"width": 1920, "height": 1080}}


@pytest.fixture
def home(page, base_url, credentials) -> HomePage:
    """A logged-in HomePage, ready to use.

    Signs in via SignInPage, waits for the dashboard, and clears the promo
    dialog — so tests for post-login screens start from a clean home page
    without repeating the login steps.
    """
    signin = SignInPage(page)
    signin.navigate(base_url)
    signin.sign_in(credentials["email"], credentials["password"])
    home_page = HomePage(page)
    home_page.wait_until_loaded()
    return home_page
