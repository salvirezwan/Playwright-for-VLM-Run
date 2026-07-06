"""Home / dashboard tests for the VLM Run app.

These reuse the `home` fixture (a logged-in HomePage) from conftest.py, so they
never repeat the sign-in steps.
"""
import re

from playwright.sync_api import expect

from pages.home_page import CATEGORIES, SECTION_PATHS, HomePage


def url_ending_in(path: str) -> re.Pattern:
    """A URL matcher that accepts `path` with an optional trailing slash and/or
    query string. Some pages (e.g. Skills) append pagination params like
    `?page=0&pageSize=30`, which are still the same page.
    """
    return re.compile(re.escape(path) + r"/?(\?.*)?$")


def test_home_banner(home: HomePage):
    """After login the home banner shows the greeting and skill filters."""
    home.expect_banner()


def test_category_filters_are_visible(home: HomePage):
    """Every skill-category filter button is present on the home page."""
    for category in CATEGORIES:
        expect(home.main.get_by_role("button", name=category, exact=True)).to_be_visible()


def test_sidebar_navigation(home: HomePage):
    """Each sidebar link navigates to its section, and Home returns."""
    for section, path in SECTION_PATHS.items():
        home.open(section)
        expect(home.page).to_have_url(url_ending_in(path))
        home.go_home()
        expect(home.page).to_have_url(url_ending_in("/dashboard"))
