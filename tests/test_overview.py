"""Overview tab tests."""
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
