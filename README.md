# VLM Run QA — Python (Playwright + pytest)

End-to-end UI tests for the VLM Run app, written in Python with
[Playwright](https://playwright.dev/python/) and `pytest`.

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows (PowerShell/CMD)
# source .venv/bin/activate    # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Install the browser(s) Playwright drives
playwright install chromium

# 4. Configure credentials
copy .env.example .env         # Windows   (cp on macOS/Linux)
# then edit .env with your BASE_URL and login details
```

> **Note:** a virtualenv is not portable. If you move this folder, delete
> `.venv/` and recreate it with the steps above.

## Running tests

```bash
pytest                         # run everything (headless, Chromium)
pytest --headed                # watch the browser
pytest --headed --slowmo 500   # slow each action down to watch clearly
pytest tests/test_signin.py    # run one file
pytest -k sign_in              # run tests matching a name
pytest --browser firefox       # different browser
```

## Recording new tests

Playwright can generate test code as you click through the app:

```bash
playwright codegen --target python-pytest https://dev-app.vlm.run/sign-in
```

Copy the locators it finds into a page object under `pages/`, then write a
short test under `tests/` that calls it.

## Reports, screenshots, videos, traces

These are **on by default** (configured in `pytest.ini`) and land in `test-results/`:

- **Screenshots** — one per test
- **Videos** — a recording per test
- **HTML report** — `test-results/report.html`
- **Traces** — saved on failure only

View a failure trace afterwards (step-by-step timeline with DOM snapshots):

```bash
playwright show-trace test-results/<...>/trace.zip
```

To save disk on passing runs, switch `--screenshot`/`--video` in `pytest.ini` to
`only-on-failure`/`retain-on-failure`.

## Layout

```
conftest.py          # loads .env, shared fixtures (base_url, credentials, viewport)
pytest.ini           # default pytest/Playwright options
pages/               # page objects — locators + actions per screen
tests/               # test scenarios
.env / .env.example  # config & secrets (.env is git-ignored)
```
