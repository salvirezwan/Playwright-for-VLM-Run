"""Page object for the conversation screen (`/c/<id>`).

Sending a message from the home composer opens a conversation here, where the
assistant streams its response. Locators verified against the live app.
"""
import re

from playwright.sync_api import Page, expect

# A conversation URL looks like /c/5749de66-e858-4625-847b-3bd66632ddbc
CONVERSATION_URL_RE = re.compile(r"/c/[0-9a-fA-F-]{8,}")


class ConversationPage:
    def __init__(self, page: Page):
        self.page = page
        # Shown while the assistant is generating; replaces the Send button.
        self.stop_response_button = page.get_by_role("button", name="Stop response")

    def wait_until_open(self, timeout: int = 30000):
        """Wait until the message opens its own conversation page."""
        self.page.wait_for_url("**/c/**", timeout=timeout)

    def expect_open(self):
        """Assert we're on a conversation URL."""
        expect(self.page).to_have_url(CONVERSATION_URL_RE)

    def expect_response_started(self, timeout: int = 30000):
        """Assert the assistant began generating a response.

        The "Stop response" button is only present while a response is being
        produced, so its appearance proves the backend accepted the request and
        the model is working.
        """
        expect(self.stop_response_button).to_be_visible(timeout=timeout)
