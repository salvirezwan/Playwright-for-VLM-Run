"""Page object for a skill's detail page (`/dashboard/skills/<id>`).

Shows the skill's files (SKILL.md, schema.json, vlmrun.yaml) in tabs, a
Code/Chat view toggle, and a metadata panel (name, version, visibility, etc.).
"""
import re

from playwright.sync_api import Page, expect

SKILL_DETAIL_URL_RE = re.compile(r"/dashboard/skills/[0-9a-fA-F-]{8,}")


class SkillDetailPage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.code_button = self.main.get_by_role("button", name="Code")
        self.chat_button = self.main.get_by_role("button", name="Chat")
        self.add_file_button = self.main.get_by_role("button", name="Add file")

    def expect_loaded(self, skill_name: str | None = None):
        expect(self.page).to_have_url(SKILL_DETAIL_URL_RE)
        expect(self.main.get_by_text("Metadata")).to_be_visible()
        if skill_name:
            expect(self.main.get_by_text(skill_name).first).to_be_visible()

    def open_file(self, filename: str):
        """Open one of the skill's file tabs (e.g. 'schema.json')."""
        self.main.get_by_role("tab", name=re.compile(re.escape(filename))).click()

    def file_button(self, filename: str):
        """The entry for a file in the Files list (for assertions)."""
        return self.main.get_by_role("button", name=filename, exact=True)
