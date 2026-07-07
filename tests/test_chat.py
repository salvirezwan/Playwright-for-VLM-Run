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
