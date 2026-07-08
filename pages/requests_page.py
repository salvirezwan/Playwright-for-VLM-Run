"""Page object for the Requests tab (`/dashboard/requests`).

Lists model requests in a table with a date-range filter, a trend chart, search,
and actions ("Try a skill", "Add"). Clicking a row opens the request detail page.
"""
import re

from playwright.sync_api import Page, expect


class RequestsPage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.heading = self.main.get_by_role("heading", name="Requests", level=2)
        self.date_range_button = self.main.get_by_role("button", name=re.compile(r"days|Last"))
        self.search_input = self.main.get_by_role("textbox", name="Search by request ID or skill name")
        self.try_a_skill_button = self.main.get_by_role("button", name="Try a skill")
        self.add_button = self.main.get_by_role("button", name="Add")
        self.table = self.main.get_by_role("table")

    def expect_loaded(self):
        expect(self.heading).to_be_visible()
        expect(self.table).to_be_visible()

    def search(self, text: str):
        self.search_input.fill(text)

    def open_request(self, request_id: str):
        """Open a request's detail page by clicking its ID cell."""
        self.main.get_by_role("cell", name=re.compile(re.escape(request_id))).first.click()

    def request_row(self, text: str):
        """A request row matched by any text it contains (for assertions)."""
        return self.main.get_by_role("row", name=re.compile(re.escape(text)))

    def open_add(self) -> "CreateRequestDialog":
        """Open the 'Create a new request' dialog."""
        self.add_button.click()
        return CreateRequestDialog(self.page)


class CreateRequestDialog:
    """The 'Create a new request' dialog (Requests > Add)."""

    def __init__(self, page: Page):
        self.page = page
        self.dialog = page.get_by_role("dialog", name="Create a new request")
        self.select_skill_button = self.dialog.get_by_role("button", name="Select a Skill or Domain")
        self.submit_button = self.dialog.get_by_role("button", name="Submit")

    def expect_open(self):
        expect(self.dialog).to_be_visible()

    def select_skill(self, name: str):
        """Pick a skill: opens the selector menu -> Skills -> Browse Skills dialog."""
        self.select_skill_button.click()
        self.page.get_by_role("menuitem", name="Skills", exact=True).click()
        browse = self.page.get_by_role("dialog", name="Browse Skills")
        browse.get_by_role("textbox", name="Search skills...").fill(name)
        browse.get_by_role("heading", name=name, level=3).first.click()

    def attach_file(self, file_path):
        # Go through the real file chooser (clicking "browse") so the app's
        # upload handler runs; setting the hidden input directly does not.
        with self.page.expect_file_chooser() as fc:
            self.dialog.get_by_text("click to browse").click()
        fc.value.set_files(str(file_path))

    def submit(self):
        """Submit the request (enabled once a file + skill are set). Spends credits."""
        expect(self.submit_button).to_be_enabled(timeout=60000)
        self.submit_button.click()
