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

    def open_add(self) -> "CreateExecutionDialog":
        """Open the 'Create a new execution' dialog."""
        self.add_button.click()
        return CreateExecutionDialog(self.page)


class CreateExecutionDialog:
    """The 'Create a new execution' dialog (Executions > Add)."""

    def __init__(self, page: Page):
        self.page = page
        self.dialog = page.get_by_role("dialog", name="Create a new execution")
        self.select_button = self.dialog.get_by_role("button", name="Select a Skill or Agent")
        self.prompt_input = self.dialog.get_by_role(
            "textbox", name="Enter instructions or leave blank to use the selected agent defaults."
        )
        # Primary action button (label changes once a file is attached).
        self.submit_button = self.dialog.get_by_role("button", name="Add Files")

    def expect_open(self):
        expect(self.dialog).to_be_visible()

    def select_skill(self, name: str):
        self.select_button.click()
        self.page.get_by_role("menuitem", name="Skills", exact=True).click()
        browse = self.page.get_by_role("dialog", name="Browse Skills")
        browse.get_by_role("textbox", name="Search skills...").fill(name)
        browse.get_by_role("heading", name=name, level=3).first.click()

    def set_prompt(self, text: str):
        self.prompt_input.fill(text)

    def attach_file(self, file_path):
        # Go through the real file chooser (clicking "browse") so the app's
        # upload handler runs; setting the hidden input directly does not.
        with self.page.expect_file_chooser() as fc:
            self.dialog.get_by_text("click to browse").click()
        fc.value.set_files(str(file_path))

    def submit(self):
        """Submit the execution (enabled once a file is attached). Spends credits."""
        expect(self.submit_button).to_be_enabled(timeout=60000)
        self.submit_button.click()
