"""Page object for the Chat app (`https://dev-chat.vlm.run`).

Chat is a SEPARATE application on its own host; the dashboard's login session
does not carry over to it (its landing shows Sign In / Sign Up). This models the
public landing: the composer, sign-in/up entry points, media filters, and the
example skill cards. Authenticated chat would require its own login flow.
"""
import re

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

    @staticmethod
    def chat_url(app_base_url: str) -> str:
        """Derive the Chat host from the dashboard base URL
        (e.g. https://dev-app.vlm.run -> https://dev-chat.vlm.run).
        """
        return app_base_url.replace("app", "chat", 1)

    def navigate(self, app_base_url: str):
        """Open the Chat app landing page."""
        self.page.goto(self.chat_url(app_base_url))

    def expect_loaded(self):
        expect(self.composer_input).to_be_visible()
        expect(self.sign_in_button).to_be_visible()

    def sign_in(self, app_base_url: str, email: str, password: str):
        """Sign in to the Chat app (its own login form; same credentials work)."""
        base = self.chat_url(app_base_url)
        self.page.goto(f"{base}/sign-in")
        self.page.get_by_role("textbox", name="Email address").fill(email)
        self.page.get_by_role("textbox", name="Password").fill(password)
        self.page.get_by_role("button", name="Sign in to chat").click()
        # Redirects back to the chat app once authenticated.
        self.page.wait_for_url(re.compile(r"dev-chat\.vlm\.run/(?!sign-in)"), timeout=30000)

    def expect_signed_in(self):
        """After login the composer is usable and Sign In is gone."""
        expect(self.composer_input).to_be_visible(timeout=30000)
        expect(self.sign_in_button).to_have_count(0)

    def compose_and_send(self, text: str):
        """Type a prompt and send it (spends credits)."""
        self.composer_input.fill(text)
        expect(self.send_button).to_be_enabled(timeout=30000)
        self.send_button.click()

    def media_filter(self, name: str):
        """A media filter button on the landing (Image / Document / Video)."""
        return self.page.get_by_role("button", name=name, exact=True)

    def example_card(self, name: str):
        """An example skill card by its title (for assertions)."""
        return self.page.get_by_role("heading", name=name, level=3)
