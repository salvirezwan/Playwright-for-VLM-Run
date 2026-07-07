"""Page object for a request's detail page (`/dashboard/requests/<id>`).

Shows the request result: view toggles (Request / Studio / Feedback / Details),
the rendered document, and the extracted data with a JSON / Form toggle.
"""
import re

from playwright.sync_api import Page, expect

REQUEST_DETAIL_URL_RE = re.compile(r"/dashboard/requests/[0-9a-fA-F-]{8,}")


class RequestDetailPage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.request_button = self.main.get_by_role("button", name="Request", exact=True)
        self.studio_button = self.main.get_by_role("button", name="Studio")
        self.feedback_button = self.main.get_by_role("button", name="Feedback")
        self.details_button = self.main.get_by_role("button", name="Details")
        self.json_button = self.main.get_by_role("button", name="JSON")
        self.form_button = self.main.get_by_role("button", name="Form")

    def expect_loaded(self):
        expect(self.page).to_have_url(REQUEST_DETAIL_URL_RE)
        expect(self.json_button).to_be_visible()

    def view_json(self):
        self.json_button.click()

    def view_form(self):
        self.form_button.click()
