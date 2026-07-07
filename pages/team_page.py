"""Page object for the Team / Organization tab
(`/dashboard/settings/organization`).

Three tabs: Profile (org name, id, created, available dollars), Members, and
Invitations. Invite/remove-member actions are out of scope for tests for now.
"""
from playwright.sync_api import Page, expect

TABS = ("Profile", "Members", "Invitations")


class TeamPage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.heading = self.main.get_by_role("heading", name="Organization", level=2)
        self.tablist = self.main.get_by_role("tablist")

    def expect_loaded(self):
        expect(self.heading).to_be_visible()
        expect(self.tablist).to_be_visible()

    def select_tab(self, name: str):
        """Switch between Profile / Members / Invitations."""
        self.main.get_by_role("tab", name=name).click()

    def expect_tab_selected(self, name: str):
        expect(self.main.get_by_role("tab", name=name)).to_have_attribute("aria-selected", "true")
