"""Page object for the Chat app (`https://dev-chat.vlm.run`).

Chat is a SEPARATE application on its own host; the dashboard's login session
does not carry over to it (its landing shows Sign In / Sign Up). This models the
public landing: the composer, sign-in/up entry points, media filters, and the
example skill cards. Authenticated chat would require its own login flow.
"""
from playwright.sync_api import Page, expect


class ChatPage:
    def __init__(self, page: Page):
        self.page = page
        self.sign_in_button = page.get_by_role("button", name="Sign In")
        self.sign_up_button = page.get_by_role("button", name="Sign Up")
        self.heading = page.get_by_role("heading", level=1)
        self.composer_input = page.get_by_role("textbox", name="Give Manus a task to work on...")
        self.add_files_button = page.get_by_role("button", name="Add files or photos")
        self.send_button = page.get_by_role("button", name="Send message")

    def navigate(self, app_base_url: str):
        """Open the Chat app, derived from the dashboard base URL
        (e.g. https://dev-app.vlm.run -> https://dev-chat.vlm.run).
        """
        self.page.goto(app_base_url.replace("app", "chat", 1))

    def expect_loaded(self):
        expect(self.composer_input).to_be_visible()
        expect(self.sign_in_button).to_be_visible()

    def media_filter(self, name: str):
        """A media filter button on the landing (Image / Document / Video)."""
        return self.page.get_by_role("button", name=name, exact=True)

    def example_card(self, name: str):
        """An example skill card by its title (for assertions)."""
        return self.page.get_by_role("heading", name=name, level=3)
