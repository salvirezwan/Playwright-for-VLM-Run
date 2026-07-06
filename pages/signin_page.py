"""Page object for the VLM Run sign-in screen.

Ported from the JS suite's `pages/signin.page.ts`. A page object keeps all the
locators and actions for one screen in one place, so tests read cleanly and a
UI change only needs fixing here.
"""
from playwright.sync_api import Page


class SignInPage:
    def __init__(self, page: Page):
        self.page = page
        # Locators — how to find each element on the page.
        self.email = page.locator("input[type='email']")
        self.password = page.locator("input[type='password']")
        self.sign_in_button = page.locator("button[type='submit']")

    def navigate(self, base_url: str):
        """Open the sign-in page."""
        self.page.goto(f"{base_url}/sign-in")

    def sign_in(self, email: str, password: str):
        """Fill in credentials and submit."""
        self.email.fill(email)
        self.password.fill(password)
        self.sign_in_button.click()
        self.page.wait_for_load_state("domcontentloaded")
