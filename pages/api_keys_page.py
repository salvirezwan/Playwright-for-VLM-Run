"""Page object for the API Keys / Developer Credentials tab
(`/dashboard/settings/api-keys`).

Shows the webhook secret and a table of API keys. Create/edit/delete controls
exist as methods, but per project scope the destructive ones are not exercised
by tests yet.
"""
import re

from playwright.sync_api import Page, expect


class ApiKeysPage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.heading = self.main.get_by_role("heading", name="Developer Credentials", level=2)
        self.filter_input = self.main.get_by_role("textbox", name="Filter by key name...")
        self.create_api_key_button = self.main.get_by_role("button", name="Create API Key")
        self.table = self.main.get_by_role("table")

    def expect_loaded(self):
        expect(self.heading).to_be_visible()
        expect(self.table).to_be_visible()
        expect(self.main.get_by_text("Webhook Secret")).to_be_visible()

    def filter_keys(self, text: str):
        self.filter_input.fill(text)

    def key_row(self, name: str):
        """The table row for a named API key (for assertions)."""
        return self.main.get_by_role("row", name=re.compile(re.escape(name)))

    # --- destructive actions (methods only; not tested yet) ------------------

    def open_create_key(self):
        """Open the Create API Key flow. (Not exercised by tests yet.)"""
        self.create_api_key_button.click()

    def edit_key(self, name: str):
        """Edit a named key. (Not exercised by tests yet.)"""
        self.key_row(name).get_by_role("button", name="Edit").click()
