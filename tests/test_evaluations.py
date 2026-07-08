"""Evaluations tab tests (list + New Evaluation dialog).

The dialog is opened and inspected but never submitted, so no evaluation is
actually run.
"""
from playwright.sync_api import expect

from pages.evaluations_page import EvaluationsPage
from pages.home_page import HomePage


def _open_evaluations(home: HomePage) -> EvaluationsPage:
    home.open("Evaluations")
    evaluations = EvaluationsPage(home.page)
    evaluations.expect_loaded()
    return evaluations


def test_evaluations_loads(home: HomePage):
    _open_evaluations(home)


def test_new_evaluation_dialog(home: HomePage):
    evaluations = _open_evaluations(home)
    dialog = evaluations.open_new_evaluation()
    dialog.expect_open()
    # Field Accuracy is the default-selected evaluator.
    expect(dialog.evaluator_checkbox("Field Accuracy")).to_be_checked()
    dialog.cancel()
    expect(dialog.dialog).to_be_hidden()


def test_run_evaluation_e2e(home: HomePage):
    """Run a real evaluation against a skill (spends credits)."""
    evaluations = _open_evaluations(home)
    dialog = evaluations.open_new_evaluation()
    dialog.expect_open()
    dialog.select_skill_source("invoice-extraction")
    dialog.run()
    # The dialog closes once the evaluation run starts.
    expect(dialog.dialog).to_be_hidden(timeout=60000)
