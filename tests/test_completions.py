"""Completions tab tests."""
from pages.completions_page import CompletionsPage
from pages.home_page import HomePage


def test_completions_loads(home: HomePage):
    home.open("Completions")
    completions = CompletionsPage(home.page)
    completions.expect_loaded()


def test_completions_filter(home: HomePage):
    home.open("Completions")
    completions = CompletionsPage(home.page)
    completions.expect_loaded()
    completions.filter_by_id("abc")
    completions.expect_loaded()
