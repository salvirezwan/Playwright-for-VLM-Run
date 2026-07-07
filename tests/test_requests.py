"""Requests tab tests (list, search, request detail)."""
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.request_detail_page import RequestDetailPage
from pages.requests_page import RequestsPage

REQUEST_ID = "186d4bf6-0843"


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
