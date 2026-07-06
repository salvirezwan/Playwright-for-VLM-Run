"""Run a skill from the home 'Ask anything' composer.

Refactored from a recorded (codegen) session: sign in, pick a model and skill,
attach a document, send it, and confirm the app opens a conversation and the
assistant starts responding.

Note: this test performs a REAL skill execution on the live app and consumes API
credits on every run. It verifies the request is accepted and a response starts
(fast, robust) rather than waiting for the full extraction to finish — that can
take several minutes and the orion-2:pro backend currently shows intermittent
retries, which would make a completion assertion slow and flaky.
"""
from pathlib import Path

from pages.conversation_page import ConversationPage
from pages.home_page import HomePage

INVOICE_PDF = Path(__file__).parent.parent / "assets" / "Invoice.pdf"


def test_run_skill_via_chat_in_home(home: HomePage):
    # Configure the composer: model, skill, and the document to process.
    home.select_model("orion-2pro")
    home.select_skill("invoice-extraction")
    home.attach_file(INVOICE_PDF)

    # Submit (send() waits for the upload to finish first).
    home.send()

    # The message opens a conversation and the assistant begins responding.
    conversation = ConversationPage(home.page)
    conversation.wait_until_open()
    conversation.expect_open()
    conversation.expect_response_started()
