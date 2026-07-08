"""Usage (Analytics) tab tests."""
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.usage_page import UsagePage


def test_usage_loads(home: HomePage):
    home.open("Usage")
    usage = UsagePage(home.page)
    usage.expect_loaded()


def test_usage_cost_tokens_toggle(home: HomePage):
    home.open("Usage")
    usage = UsagePage(home.page)
    usage.expect_loaded()
    usage.view_tokens()
    usage.view_cost()
    usage.expect_loaded()


def test_usage_filters_present(home: HomePage):
    home.open("Usage")
    usage = UsagePage(home.page)
    usage.expect_loaded()
    # The filter/grouping dropdowns (API key, Skill, Product, Group by, ...).
    expect(usage.comboboxes().first).to_be_visible()
    assert usage.comboboxes().count() >= 5
    expect(usage.combobox_with_text("Group by").first).to_be_visible()
