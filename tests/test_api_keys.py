"""API Keys tab tests (read-only).

Per current scope, key creation/editing/deletion is not exercised.
"""
from playwright.sync_api import expect

from pages.api_keys_page import ApiKeysPage
from pages.home_page import HomePage


def test_api_keys_loads(home: HomePage):
    home.open("API Keys")
    api_keys = ApiKeysPage(home.page)
    api_keys.expect_loaded()


def test_api_keys_shows_default_key(home: HomePage):
    home.open("API Keys")
    api_keys = ApiKeysPage(home.page)
    api_keys.expect_loaded()
    expect(api_keys.key_row("Default API Key").first).to_be_visible()
