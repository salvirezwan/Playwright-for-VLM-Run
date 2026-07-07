"""Page object for the Executions tab (`/dashboard/agents/executions`).

Lists agent executions in a table (heading reads "Agent Executions"), with a
date-range filter, trend chart, search, and "Try a skill" / "Add" actions.
"""
import re

from playwright.sync_api import Page, expect


class ExecutionsPage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.heading = self.main.get_by_role("heading", name="Agent Executions", level=2)
        self.date_range_button = self.main.get_by_role("button", name=re.compile(r"days|Last"))
        self.search_input = self.main.get_by_role("textbox", name="Search by skill name or execution ID")
        self.try_a_skill_button = self.main.get_by_role("button", name="Try a skill")
        self.add_button = self.main.get_by_role("button", name="Add")
        self.table = self.main.get_by_role("table")

    def expect_loaded(self):
        expect(self.heading).to_be_visible()
        expect(self.table).to_be_visible()

    def search(self, text: str):
        self.search_input.fill(text)
