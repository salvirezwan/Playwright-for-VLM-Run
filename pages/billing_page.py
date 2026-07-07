"""Page object for the Billing tab (`/dashboard/settings/billing`).

Shows the current plan, a "Manage Subscriptions" action, and a billing-history
table with Stripe invoice links. Payment/subscription changes are out of scope
for tests for now.
"""
from playwright.sync_api import Page, expect


class BillingPage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.heading = self.main.get_by_role("heading", name="Billing", level=2)
        self.current_plan_heading = self.main.get_by_role("heading", name="Current Plan", level=3)
        self.billing_history_heading = self.main.get_by_role("heading", name="Billing History", level=3)
        self.manage_subscriptions_button = self.main.get_by_role("button", name="Manage Subscriptions")
        self.table = self.main.get_by_role("table")

    def expect_loaded(self):
        expect(self.heading).to_be_visible()
        expect(self.current_plan_heading).to_be_visible()
        expect(self.billing_history_heading).to_be_visible()
        expect(self.table).to_be_visible()
