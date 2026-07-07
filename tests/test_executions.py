"""Executions tab tests."""
from pages.executions_page import ExecutionsPage
from pages.home_page import HomePage


def test_executions_loads(home: HomePage):
    home.open("Executions")
    executions = ExecutionsPage(home.page)
    executions.expect_loaded()


def test_executions_search(home: HomePage):
    home.open("Executions")
    executions = ExecutionsPage(home.page)
    executions.expect_loaded()
    executions.search("invoice")
    executions.expect_loaded()  # table still renders after typing a query
