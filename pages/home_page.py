"""Page object for the VLM Run home / dashboard screen.

Ported from the JS suite's `pages/home.page.ts`, but with locators re-derived
against the live app (`dev-app.vlm.run/dashboard`) rather than copied. The JS
version used brittle XPath / `text=` selectors; on the live app the sidebar is a
list of `role=link` items and the category filters are `role=button`, so we use
`get_by_role` throughout — these survive UI tweaks.

Notes discovered while verifying against the live app:
- After sign-in the app lands on `/dashboard` (not `/overview`).
- An "Orion 2" promo dialog covers the page on landing; dismiss it with Escape.
- `networkidle` never settles on this app (it holds open connections), so we
  wait on the URL and on elements, never on network idle.
"""
from playwright.sync_api import Page, expect

# Sidebar section link names -> the path they navigate to. Used by open() and to
# assert navigation landed where we expect.
SECTION_PATHS = {
    "Home": "/dashboard",
    "Overview": "/dashboard/overview",
    "Skills": "/dashboard/skills",
    "Requests": "/dashboard/requests",
    "Executions": "/dashboard/agents/executions",
    "Completions": "/dashboard/chat-completions",
    "Evaluations": "/dashboard/evaluations",
    "Usage": "/dashboard/analytics/usage",
    "API Keys": "/dashboard/settings/api-keys",
    "Team": "/dashboard/settings/organization",
    "Billing": "/dashboard/settings/billing",
}

# These sidebar links open a different host (external), so we don't assert an
# in-app path for them.
EXTERNAL_SECTIONS = ("Chat", "Docs")

# Category filter buttons on the home dashboard.
CATEGORIES = (
    "Favorites", "Healthcare", "Construction",
    "Document Extraction", "Media", "All Skills",
)


class HomePage:
    def __init__(self, page: Page):
        self.page = page

        # Main content area.
        self.main = page.get_by_role("main")
        # Level-1 greeting ("Welcome, <name>") — name is account-specific, so we
        # only ever assert it's visible, never its exact text.
        self.welcome_heading = self.main.get_by_role("heading", level=1)
        self.search_skills_input = self.main.get_by_role("textbox", name="Search skills...")
        self.ask_input = self.main.get_by_role("textbox", name="Ask anything...")
        self.send_button = self.main.get_by_role("button", name="Send message")

        # Left sidebar: a <complementary> landmark holding the nav links, the
        # remaining-balance readout, and the user menu button at the bottom.
        self.sidebar = page.get_by_role("complementary")
        self.collapse_sidebar_button = self.sidebar.get_by_role("button", name="Collapse sidebar")
        # The user menu is the last button in the sidebar (its accessible name is
        # the account's name + email, which we must not hardcode).
        self.user_menu_button = self.sidebar.get_by_role("button").last

        # The one-time promo dialog shown on first landing.
        self.welcome_dialog = page.get_by_role("dialog", name="Orion 2")

    # --- lifecycle -----------------------------------------------------------

    def wait_until_loaded(self):
        """Wait for the dashboard to be ready, then clear the promo dialog.

        Call this right after signing in. Reusable entry point for any test that
        starts from a logged-in home page.
        """
        self.page.wait_for_url("**/dashboard", timeout=20000)
        self.dismiss_welcome_dialog()
        expect(self.welcome_heading).to_be_visible()

    def dismiss_welcome_dialog(self):
        """Close the "Orion 2" promo dialog if it's showing (best-effort).

        The dialog only appears sometimes (e.g. once per account/session), so a
        miss is not a failure.
        """
        try:
            expect(self.welcome_dialog).to_be_visible(timeout=5000)
        except AssertionError:
            return  # dialog didn't appear this time
        self.page.keyboard.press("Escape")
        expect(self.welcome_dialog).to_be_hidden(timeout=5000)

    # --- navigation ----------------------------------------------------------

    def open(self, section: str):
        """Click a left-sidebar section link by its visible name.

        `section` is one of the keys in SECTION_PATHS or EXTERNAL_SECTIONS
        (e.g. "Billing", "API Keys", "Skills").
        """
        self.sidebar.get_by_role("link", name=section, exact=True).click()

    def go_home(self):
        """Return to the home dashboard via the sidebar Home link."""
        self.open("Home")

    # --- skill catalogue -----------------------------------------------------

    def filter_by(self, category: str):
        """Click a category filter button (e.g. "Healthcare", "All Skills")."""
        self.main.get_by_role("button", name=category, exact=True).click()

    def search_skills(self, text: str):
        """Type into the "Search skills..." box to filter the skill cards."""
        self.search_skills_input.fill(text)

    def open_skill(self, name: str):
        """Open a skill card by its title (a level-3 heading on the card)."""
        self.main.get_by_role("heading", name=name, level=3).click()

    # --- ask-anything composer ----------------------------------------------

    def ask(self, text: str):
        """Type a prompt into the "Ask anything..." composer."""
        self.ask_input.fill(text)

    def select_model(self, model: str):
        """Open the model picker and choose a model.

        On a fresh page the picker button reads "Auto". Menu items are rendered
        as a single token, e.g. "orion-2pro", "orion-2opus-4.8".
        """
        self.main.get_by_role("button", name="Auto").click()
        self.page.get_by_role("menuitem", name=model, exact=True).click()

    def select_skill(self, name: str):
        """Open the "Browse Skills" dialog, filter by name, and pick a skill.

        Note: some names (e.g. "invoice-extraction") belong to more than one
        skill, so we take the first match after filtering.
        """
        self.main.get_by_role("button", name="No skill selected").click()
        dialog = self.page.get_by_role("dialog", name="Browse Skills")
        dialog.get_by_role("textbox", name="Search skills...").fill(name)
        dialog.get_by_role("heading", name=name, level=3).first.click()

    def attach_file(self, file_path):
        """Attach a file to the composer (via the hidden file input)."""
        self.page.locator("input[type='file']").set_input_files(str(file_path))

    def send(self):
        """Submit the composer message.

        The Send button stays disabled until an attached file finishes
        uploading, so we wait for it to enable before clicking.
        """
        expect(self.send_button).to_be_enabled(timeout=60000)
        self.send_button.click()

    # --- user menu -----------------------------------------------------------

    def open_user_menu(self):
        """Open the account menu at the bottom of the sidebar."""
        self.user_menu_button.click()

    def sign_out(self):
        """Open the account menu and sign out."""
        self.open_user_menu()
        self.page.get_by_role("menuitem", name="Sign out").click()
        self.page.wait_for_load_state("domcontentloaded")

    # --- assertions ----------------------------------------------------------

    def expect_banner(self):
        """Assert the home banner and its controls are present.

        Uses a partial aria snapshot: the welcome name and API-key value are
        account-specific, so we match them with regex rather than fixed text.
        The category buttons and search box are stable across accounts.
        """
        expect(self.main).to_match_aria_snapshot(
            """
            - heading /Welcome/ [level=1]
            - text: "API Key:"
            - button /sk-/
            - textbox "Search skills..."
            - button "Favorites"
            - button "Healthcare"
            - button "Construction"
            - button "Document Extraction"
            - button "Media"
            - button "All Skills"
            """
        )
