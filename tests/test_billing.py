"""Billing tab tests (read-only).

Per current scope, subscription/payment actions are not exercised.
"""
from pages.billing_page import BillingPage
from pages.home_page import HomePage


def test_billing_loads(home: HomePage):
    home.open("Billing")
    billing = BillingPage(home.page)
    billing.expect_loaded()
