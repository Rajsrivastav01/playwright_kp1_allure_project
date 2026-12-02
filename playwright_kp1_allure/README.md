# Playwright Python + Pytest + Allure — KP1 Practical Project

This small project demonstrates the Playwright KP1 topics using Python Playwright,
Pytest fixtures, and Allure reporting. It uses local HTML practice pages, so most
tests do not depend on an external website.

## Setup

Requires Python 3.9+.

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install packages and Chromium:
```bash
pip install -r requirements.txt
playwright install chromium
```

Install Allure Commandline separately and make sure `allure --version` works.
The Allure CLI requires a supported Java runtime for Allure Report 2.

## Run tests and create report

From the project root:

```bash
pytest --alluredir=allure-results
allure generate allure-results --clean -o allure-report
allure open allure-report
```

Or serve a temporary report:
```bash
allure serve allure-results
```

To clear previous result files before a new run:
```bash
pytest --clean-alluredir --alluredir=allure-results
```

`--clean` on `allure generate` cleans the generated report output directory.
`--clean-alluredir` cleans the raw results directory before pytest starts.

## Topics demonstrated

- Navigation: `goto`, `reload`, `go_back`, `go_forward`
- Frames: `frame_locator`; return to main page by using `page` locators again
- Dialogs: `page.once("dialog", handler)` and `accept()` / `dismiss()`
- Tabs: `context.expect_page()`
- Browser settings: launch options and `browser.new_context(...)`
- Headless mode: change `headless=False` to `headless=True` in `conftest.py`
- Browser instance and cleanup: session-scoped browser fixture and `browser.close()`
- Basic auth: `http_credentials` example in test file
- Element lookup: `locator()` and `count()` / `all()`
- XPath and CSS: `xpath=...` and `css=...`
- Clicks: `click()`, `dblclick()`, `click(button="right")`, `evaluate(...click())`
- Attributes and text: `get_attribute()`, `inner_text()`, `input_value()`
- Waits: Playwright action auto-waiting and retrying `expect(...)` assertions
- Cookies: `add_cookies()`, overwrite with same cookie name/domain/path, `clear_cookies()`
- Relative locators: Playwright has no Selenium-style above/below/left/right/near API.
  Use scoped/chained locators, CSS relationships, or XPath axes such as `..`, `following-sibling`,
  `preceding-sibling`; use `locator.filter()` where appropriate.
- Chaining and optimized locators: scope from a stable parent and prefer role/label/test-id locators.
- Upload: `set_input_files()`
- Allure: epic, feature, title, steps, skipped status, failure screenshot attachment.

## Important Playwright notes

1. There is no Selenium `WebDriver` or `findElement()` in Playwright. The comparable
   browser object is `Browser`; `page.locator()` is the normal element lookup API.
2. You do not switch into and out of an iframe as in Selenium. Use `frame_locator()`
   to target iframe contents, then use `page` again for the main document.
3. Playwright automatically waits for locator actions to become actionable. The
   default locator action timeout is 30 seconds. `expect()` assertions retry until
   they pass; the default assertion timeout is 5 seconds.
4. JavaScript click is shown for exam comparison only. Prefer normal `click()` because
   it performs Playwright actionability checks.
5. Basic-auth example is commented because it needs a real protected test URL and
   credentials. Do not put real passwords in source control.
