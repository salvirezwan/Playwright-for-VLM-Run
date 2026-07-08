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

    # Expected columns in the completions table.
    COLUMNS = ("ID", "Model", "Input Tokens", "Output Tokens", "Status", "Tokens", "Credit Cost", "Created")

    def expect_loaded(self):
        expect(self.heading).to_be_visible()
        expect(self.table).to_be_visible()

    def expect_columns(self):
        """All expected column headers are present."""
        for column in self.COLUMNS:
            expect(self.main.get_by_role("columnheader", name=column).first).to_be_visible()

    def filter_by_id(self, text: str):
        self.filter_input.fill(text)

    def open_date_range(self):
        """Open the date-range selector (returns the popup locator)."""
        self.date_range_button.click()
        return (
            self.page.get_by_role("menu")
            .or_(self.page.get_by_role("listbox"))
            .or_(self.page.get_by_role("dialog"))
        )

    def rows(self):
        """Data rows in the completions table (excludes the header row)."""
        return self.table.get_by_role("row")

    def open_completion(self, completion_id: str):
        """Open a completion's detail by clicking its row (if any exist)."""
        self.main.get_by_role("cell", name=re.compile(re.escape(completion_id))).first.click()
