"""Page object for the Skills tab (`/dashboard/skills`).

Lists the account's visual skills in a table. You can filter, sort, toggle the
public library, create a skill (a dropdown menu), and open a skill's detail page.
"""
import re

from playwright.sync_api import Page, expect


class SkillsPage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.heading = self.main.get_by_role("heading", name="Skills", level=2)
        self.filter_input = self.main.get_by_role("textbox", name="Filter skills by name")
        self.public_skills_button = self.main.get_by_role("button", name="Public Skills")
        self.create_skill_button = self.main.get_by_role("button", name="Create Skill")
        self.table = self.main.get_by_role("table")
        # Create-skill dropdown items (present after opening the menu).
        self.build_with_orion_item = page.get_by_role("menuitem", name="Build with Orion")
        self.upload_skill_item = page.get_by_role("menuitem", name="Upload a skill")

    def expect_loaded(self):
        expect(self.heading).to_be_visible()
        expect(self.table).to_be_visible()

    def filter_skills(self, text: str):
        self.filter_input.fill(text)

    def sort_by(self, column: str, direction: str = "Asc"):
        """Sort by a column. Clicking the header opens a menu; pick Asc or Desc."""
        self.main.get_by_role("button", name=column, exact=True).click()
        self.page.get_by_role("menuitem", name=direction).click()

    def toggle_public_skills(self):
        self.public_skills_button.click()

    def open_create_menu(self):
        """Open the Create Skill dropdown (exposes Build with Orion / Upload a skill)."""
        self.create_skill_button.click()

    def open_skill(self, name: str):
        """Open a skill's detail page by clicking its row."""
        self.main.get_by_role("cell", name=re.compile(re.escape(name))).first.click()

    def skill_row(self, name: str):
        """The table row for a given skill (for assertions)."""
        return self.main.get_by_role("row", name=re.compile(re.escape(name)))
