"""Overview tab tests."""
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.overview_page import TABS, OverviewPage


def test_overview_loads(home: HomePage):
    home.open("Overview")
    overview = OverviewPage(home.page)
    overview.expect_loaded()


def test_overview_tabs_switch(home: HomePage):
    home.open("Overview")
    overview = OverviewPage(home.page)
    overview.expect_loaded()
    for tab in TABS:
        overview.select_tab(tab)
        overview.expect_tab_selected(tab)


def test_overview_date_range_opens(home: HomePage):
    home.open("Overview")
    overview = OverviewPage(home.page)
    overview.expect_loaded()
    overview.date_range_button.click()
    # A popup (menu/listbox/dialog) with range options appears.
    popup = (
        home.page.get_by_role("menu")
        .or_(home.page.get_by_role("listbox"))
        .or_(home.page.get_by_role("dialog"))
    )
    expect(popup.first).to_be_visible()
