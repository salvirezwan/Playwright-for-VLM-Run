"""Executions tab tests."""
from pathlib import Path

from playwright.sync_api import expect

from pages.executions_page import ExecutionsPage
from pages.home_page import HomePage

INVOICE_PDF = Path(__file__).parent.parent / "assets" / "Invoice.pdf"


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


def test_configure_execution_dialog(home: HomePage):
    """Configure the 'Create a new execution' dialog: pick a skill, attach a
    file, and confirm it is ready.

    Note: like the request dialog, Submit does not respond to an automated click
    (app-side trusted-gesture / upload dependency); the real skill-run flow with
    credits is covered by test_compose_and_run.py.
    """
    home.open("Executions")
    executions = ExecutionsPage(home.page)
    executions.expect_loaded()
    dialog = executions.open_add()
    dialog.expect_open()
    dialog.select_skill("invoice-extraction")
    dialog.attach_file(INVOICE_PDF)
    expect(dialog.dialog.get_by_text("Invoice.pdf")).to_be_visible()
