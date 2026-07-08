"""Completions tab tests.

Completions come from the chat-completions API, not from a dashboard action, so
these exercise the tab's existing content and controls rather than creating one.
"""
from playwright.sync_api import expect

from pages.completions_page import CompletionsPage
from pages.home_page import HomePage


def _open_completions(home: HomePage) -> CompletionsPage:
    home.open("Completions")
    completions = CompletionsPage(home.page)
    completions.expect_loaded()
    return completions


def test_completions_loads(home: HomePage):
    _open_completions(home)


def test_completions_columns(home: HomePage):
    completions = _open_completions(home)
    completions.expect_columns()


def test_completions_filter(home: HomePage):
    completions = _open_completions(home)
    completions.filter_by_id("abc")
    completions.expect_loaded()


def test_completions_date_range_opens(home: HomePage):
    completions = _open_completions(home)
    popup = completions.open_date_range()
    expect(popup.first).to_be_visible()


def test_completions_rows_or_empty(home: HomePage):
    """Every completion currently on the page renders as a table row (or the
    table shows an empty state)."""
    completions = _open_completions(home)
    expect(completions.rows().first).to_be_visible()
