"""Page object for the Usage tab (`/dashboard/analytics/usage`).

An analytics view with a Cost/Tokens toggle, several filter dropdowns (API key,
Skill, Product, Group by, Chart metric), a date range, and usage charts/totals.
"""
from playwright.sync_api import Page, expect


class UsagePage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.heading = self.main.get_by_role("heading", name="Usage", level=2)
        self.cost_button = self.main.get_by_role("button", name="Cost", exact=True)
        self.tokens_button = self.main.get_by_role("button", name="Tokens", exact=True)

    def expect_loaded(self):
        expect(self.heading).to_be_visible()
        expect(self.cost_button).to_be_visible()
        expect(self.tokens_button).to_be_visible()

    def view_cost(self):
        self.cost_button.click()

    def view_tokens(self):
        self.tokens_button.click()

    def comboboxes(self):
        """All the filter/grouping dropdowns on the page."""
        return self.main.get_by_role("combobox")

    def combobox_with_text(self, text: str):
        """A filter dropdown located by its visible text (e.g. 'Skill', 'Group by').

        These render their label and current value together (e.g. 'Skill All'),
        so we match by contained text rather than accessible name.
        """
        return self.main.get_by_role("combobox").filter(has_text=text)
