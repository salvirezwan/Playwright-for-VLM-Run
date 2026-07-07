"""Usage (Analytics) tab tests."""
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
