"""Page objects for the Evaluations tab (`/dashboard/evaluations`).

Shows evaluation summary stats and a runs table, with a "New Evaluation" button
that opens a configuration dialog.
"""
from playwright.sync_api import Page, expect


class EvaluationsPage:
    def __init__(self, page: Page):
        self.page = page
        self.main = page.get_by_role("main")
        self.heading = self.main.get_by_role("heading", name="Evaluations", level=2)
        self.new_evaluation_button = self.main.get_by_role("button", name="New Evaluation")
        self.table = self.main.get_by_role("table")

    def expect_loaded(self):
        expect(self.heading).to_be_visible()
        expect(self.table).to_be_visible()

    def open_new_evaluation(self) -> "NewEvaluationDialog":
        self.new_evaluation_button.click()
        return NewEvaluationDialog(self.page)


class NewEvaluationDialog:
    """The 'New Evaluation' configuration dialog."""

    def __init__(self, page: Page):
        self.page = page
        self.dialog = page.get_by_role("dialog", name="New Evaluation")
        self.source_button = self.dialog.get_by_role("button", name="Select agent, domain, or skill...")
        self.evaluate_button = self.dialog.get_by_role("button", name="Evaluate")
        self.cancel_button = self.dialog.get_by_role("button", name="Cancel")
        self.close_button = self.dialog.get_by_role("button", name="Close")

    def expect_open(self):
        expect(self.dialog).to_be_visible()
        # Evaluate stays disabled until a source is chosen.
        expect(self.evaluate_button).to_be_disabled()

    def evaluator_checkbox(self, name: str):
        """A named evaluator toggle (Field Accuracy / Fuzzy Match / LLM Judge / Exact Match)."""
        return self.dialog.get_by_role("checkbox", name=name)

    def toggle_evaluator(self, name: str):
        self.evaluator_checkbox(name).click()

    def select_skill_source(self, name: str):
        """Choose a skill as the evaluation source (Source -> Skills -> skill)."""
        self.source_button.click()
        self.page.get_by_role("menuitem", name="Skills", exact=True).click()
        self.page.get_by_role("menuitem", name=name, exact=True).first.click()

    def run(self):
        """Start the evaluation (Evaluate enables once a source is chosen). Spends credits."""
        expect(self.evaluate_button).to_be_enabled(timeout=30000)
        self.evaluate_button.click()

    def cancel(self):
        self.cancel_button.click()
