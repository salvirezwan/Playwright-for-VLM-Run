# CLAUDE.md — VLM Run QA (Python)

Context for Claude Code working in this repo. Read this first, then `README.md` and `conftest.py`.

## What this is

End-to-end **QA automation for the VLM Run app** (`dev-app.vlm.run`), written in
**Python + Playwright + pytest**, using the **Page Object Model (POM)**.

## ⚠️ Status: incomplete — work in progress

- **This Python suite is incomplete.** Only the sign-in flow is ported so far. Most
  screens still need page objects and tests. Expect to keep building it out.
- **The Node/JS version (in the `./` reference subfolder) is ALSO incomplete** and
  under active development. Treat it as a *reference, not a finished spec* — it has
  gaps, stray imports, and hardcoded values. Port from it, but verify against the
  live app; don't assume its coverage is complete or its locators current.

## Reference: the Node/JS suite

The original JS/TypeScript version of this suite ships as a **subfolder in this repo**.
Use it to look up, when porting a screen:
- **locators** (e.g. `pages/signin.page.ts`),
- **page-object methods** and the actions they perform,
- **aria snapshots** (the `- heading "..."` blocks — the text format is identical in Python).

JS→Python translation rules: camelCase → snake_case; drop `await`; `{ name: 'X' }` →
`name="X"`; `toMatchAriaSnapshot` → `to_match_aria_snapshot`. Aria-snapshot *text* copies
as-is; **baseline screenshots must be regenerated** in Python (`pytest --update-snapshots`),
never reused from JS.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
playwright install chromium
# copy .env.example to .env and fill in BASE_URL + credentials (.env is git-ignored)
pytest --headed                 # run and watch
```

Config (BASE_URL, VLM_EMAIL, VLM_PASSWORD, VLMRUN_API_KEY) is read from `.env` via
`conftest.py` — **never hardcode URLs or credentials in tests or page objects.**

## Artifacts: screenshots, videos, reports, traces

`pytest.ini` enables these by default; everything lands in `./test-results/`:
- **Screenshots** — one per test (`--screenshot=on`).
- **Videos** — a recording per test (`--video=on`).
- **HTML report** — `test-results/report.html` (open in a browser).
- **Traces** — saved only on failure (`--tracing=retain-on-failure`). View with
  `playwright show-trace test-results/<...>/trace.zip` — a step-by-step timeline with
  DOM snapshots, the single best tool for debugging a failure.

To save disk on green runs, switch `--screenshot`/`--video` to `only-on-failure`/`retain-on-failure`.

## The intended workflow (record → reproduce)

The user performs the test steps manually while Playwright records them, then those steps
become automated tests:

```bash
playwright codegen --target python-pytest https://dev-app.vlm.run/sign-in
```

Do the flow by hand in the opened browser; codegen writes the matching Python.
**Do not commit raw codegen output.** Refactor it into the POM (below) — codegen is only
for *discovering correct locators*.

## Page Object Model — structure and the maintenance plan

**Golden rule: locators live ONLY in page objects, never in tests.** A test is a readable
sequence of intent (`signin.sign_in(...)`, `home.open("Billing")`); a page object owns the
locators and the actions. This is what makes updates cheap.

- `pages/<screen>_page.py` — a class with locators in `__init__` and one method per action.
- `tests/test_<area>.py` — scenarios that call page-object methods and assert outcomes.
- Name methods by **intent** (`open_billing`), not mechanics (`click_button_3`).
- Prefer **robust locators** in this order: `get_by_role` → `get_by_label` →
  `get_by_test_id` → `get_by_text` → CSS → XPath (last resort — brittle). Robust locators
  survive UI tweaks, so there's less to fix later.

### When steps in a test change (the update playbook)

UI changes are the normal case, not a failure. When a test breaks, **diagnose first, then
fix the smallest thing.** Do NOT re-record the whole test.

1. **See what broke.** Run `pytest --headed --slowmo 500` to watch, or open the failure
   trace (`playwright show-trace ...`). A locator timeout error names the exact locator
   that no longer matches — that's your pointer.

2. **Classify the change and fix at the right layer:**

   | What changed | Fix | Blast radius |
   |---|---|---|
   | An element's selector (button renamed/moved) | Update **one locator** in the page object | Every test using it is fixed at once |
   | An action's flow (e.g. a new confirm dialog) | Update the **method** in the page object | All callers fixed at once |
   | A brand-new step in the scenario | Add a **method** to the page object, then call it in the test | Just that test |
   | A step removed | Remove the **call** from the test (and the method if now unused) | Just that test |
   | Page content legitimately changed | **Regenerate** the aria snapshot / screenshot baseline — don't hand-patch | The affected assertion |

3. **Re-discover a locator** by re-running `codegen` on just that one screen and copying
   the new selector into the page object. You update *one line*, not the test.

4. **Assertions that are structural** (`to_match_aria_snapshot`, `to_have_screenshot`)
   are expected to drift as the UI evolves — regenerate them deliberately with
   `pytest --update-snapshots` after confirming the new UI is correct, rather than editing
   the expected text by hand.

The payoff of this discipline: a UI change usually means editing **one locator or one
method in one page object**, and every test that uses it is fixed automatically — no
re-recording, no hunting through test files.

## Conventions

- Sync Playwright API (no `async`/`await`) — that's what `pytest-playwright` provides.
- One page object per screen; import it in the test.
- Reuse `SignInPage` (and future `HomePage`) for login/navigation — don't repeat those steps.
- Keep `.env` out of git; update `.env.example` when adding new config keys.
