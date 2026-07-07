"""Page object for the Overview tab (`/dashboard/overview`).

An analytics dashboard: a date-range button, four tabs (Overall / Requests /
Executions / Completions), each showing summary stats and charts.
"""
import re

from playwright.sync_api import Page, expect

TABS = ("Overall", "Requests", "Executions", "Completions")


class OverviewPage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.heading = self.main.get_by_role("heading", name="Overview", level=2)
        # A date-range selector, e.g. "Last 90 days".
        self.date_range_button = self.main.get_by_role("button", name=re.compile(r"days|Last"))
        self.tablist = self.main.get_by_role("tablist")

    def expect_loaded(self):
        expect(self.heading).to_be_visible()
        expect(self.tablist).to_be_visible()

    def select_tab(self, name: str):
        """Switch to one of the Overview tabs (Overall/Requests/Executions/Completions)."""
        self.main.get_by_role("tab", name=name).click()

    def expect_tab_selected(self, name: str):
        expect(self.main.get_by_role("tab", name=name)).to_have_attribute("aria-selected", "true")
        expect(self.main.get_by_role("tabpanel")).to_be_visible()
