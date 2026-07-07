"""Team / Organization tab tests (read-only).

Per current scope, inviting/removing members is not exercised.
"""
from pages.home_page import HomePage
from pages.team_page import TABS, TeamPage


def test_team_loads(home: HomePage):
    home.open("Team")
    team = TeamPage(home.page)
    team.expect_loaded()


def test_team_tabs_switch(home: HomePage):
    home.open("Team")
    team = TeamPage(home.page)
    team.expect_loaded()
    for tab in TABS:
        team.select_tab(tab)
        team.expect_tab_selected(tab)
