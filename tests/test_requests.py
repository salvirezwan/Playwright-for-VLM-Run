"""Requests tab tests (list, search, request detail)."""
from pathlib import Path

from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.request_detail_page import RequestDetailPage
from pages.requests_page import RequestsPage

REQUEST_ID = "186d4bf6-0843"
INVOICE_PDF = Path(__file__).parent.parent / "assets" / "Invoice.pdf"


def _open_requests(home: HomePage) -> RequestsPage:
    home.open("Requests")
    requests = RequestsPage(home.page)
    requests.expect_loaded()
    return requests


def test_requests_loads(home: HomePage):
    _open_requests(home)


def test_requests_search(home: HomePage):
    requests = _open_requests(home)
    requests.search("invoice-extraction")
    expect(requests.request_row("invoice-extraction").first).to_be_visible()


def test_open_request_detail(home: HomePage):
    requests = _open_requests(home)
    requests.open_request(REQUEST_ID)
    detail = RequestDetailPage(home.page)
    detail.expect_loaded()
    # The extracted data can be viewed as Form and JSON.
    detail.view_form()
    detail.view_json()


def test_configure_request_dialog(home: HomePage):
    """Configure the 'Create a new request' dialog: pick a skill, attach a file,
    and confirm it is ready to submit.

    Note: the real skill-run-on-a-document flow is covered end-to-end (with
    credits) by test_compose_and_run.py. The Add dialog's Submit button does not
    respond to an automated click (an app-side trusted-gesture / upload-completion
    dependency), so we verify the dialog reaches a ready-to-submit state rather
    than clicking Submit.
    """
    requests = _open_requests(home)
    dialog = requests.open_add()
    dialog.expect_open()
    dialog.select_skill("invoice-extraction")
    dialog.attach_file(INVOICE_PDF)
    expect(dialog.dialog.get_by_text("Invoice.pdf")).to_be_visible()
    expect(dialog.submit_button).to_be_enabled()
