"""Page object for the Completions tab (`/dashboard/chat-completions`).

Lists chat completions in a table with a date-range filter, trend chart, and a
filter-by-ID box.
"""
import re

from playwright.sync_api import Page, expect


class CompletionsPage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.heading = self.main.get_by_role("heading", name="Completions", level=2)
        self.date_range_button = self.main.get_by_role("button", name=re.compile(r"days|Last"))
        self.filter_input = self.main.get_by_role("textbox", name="Filter by completion ID")
        self.table = self.main.get_by_role("table")

    def expect_loaded(self):
        expect(self.heading).to_be_visible()
        expect(self.table).to_be_visible()

    def filter_by_id(self, text: str):
        self.filter_input.fill(text)
