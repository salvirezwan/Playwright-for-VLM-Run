"""Chat app tests (public landing).

Chat is a separate app requiring its own sign-in, so these cover the public
landing page — no dashboard login needed.
"""
from playwright.sync_api import Page, expect

from pages.chat_page import ChatPage


def test_chat_landing_loads(page: Page, base_url: str):
    chat = ChatPage(page)
    chat.navigate(base_url)
    chat.expect_loaded()


def test_chat_media_filters_present(page: Page, base_url: str):
    chat = ChatPage(page)
    chat.navigate(base_url)
    chat.expect_loaded()
    for media in ("Image", "Document", "Video"):
        expect(chat.media_filter(media).first).to_be_visible()


def test_chat_sign_in_and_send(page: Page, base_url: str, credentials: dict):
    """Sign in to the Chat app and send a message (spends credits)."""
    chat = ChatPage(page)
    chat.sign_in(base_url, credentials["email"], credentials["password"])
    chat.expect_signed_in()
    chat.compose_and_send("Reply with a single short sentence saying hello.")
    # The composer switches to a "Stop response" state while the assistant replies.
    expect(page.get_by_role("button", name="Stop response")).to_be_visible(timeout=30000)
