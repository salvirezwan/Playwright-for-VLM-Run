"""Sign-in tests for the VLM Run app."""
import re

from playwright.sync_api import Page, expect

from pages.signin_page import SignInPage


def test_sign_in_successful(page: Page, base_url: str, credentials: dict):
    """Logging in with valid credentials lands on a dashboard page."""
    signin = SignInPage(page)
    signin.navigate(base_url)
    signin.sign_in(credentials["email"], credentials["password"])

    # After a successful login the URL should change to a dashboard-like route.
    expect(page).to_have_url(re.compile(r"overview|home|dashboard|projects"))
