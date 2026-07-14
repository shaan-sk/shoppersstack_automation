# ShoppersStack Selenium Automation Framework

A scalable, maintainable, and production-ready web automation framework built with **Python**, **Selenium**, and **Pytest** for the **ShoppersStack** application. The framework incorporates a clean **Page Object Model (POM)** architecture, explicit waits, reusable utilities, logging, HTML reporting, screenshot capture on test failures, and cross-browser execution.

## ✨ Features
- ✅ **Page Object Model (POM)** — clean separation of tests and page logic
- ✅ **Reusable BasePage** — click, type, wait, get_text, is_visible, scroll, etc.
- ✅ **Explicit Waits** using `WebDriverWait` + `expected_conditions`
- ✅ **Automatic WebDriver management** via `webdriver-manager` (no manual driver downloads)
- ✅ **Logging** to both console and file (`logs/automation.log`)
- ✅ **HTML report** via `pytest-html` (`reports/report.html`)
- ✅ **Auto screenshot on failure** (`screenshots/*.png`)
- ✅ **Cross-browser**: Chrome / Firefox / Edge (via CLI flag)
- ✅ **Modular & extensible** structure

## 📁 Project Structure
```
shoppersstack_automation/
├── config/
│   └── config.py              # URLs, timeouts, browser defaults
├── pages/
│   ├── base_page.py           # Reusable Selenium wrappers
│   ├── home_page.py
│   ├── search_results_page.py
│   ├── product_page.py
│   ├── login_page.py
│   └── signup_page.py
├── tests/
│   ├── test_home.py
│   ├── test_search.py
│   ├── test_login.py
│   └── test_end_to_end.py
├── utils/
│   ├── driver_factory.py      # Cross-browser driver creation
│   └── logger.py              # Console + file logger
├── logs/                      # auto-generated
├── reports/                   # auto-generated HTML reports
├── screenshots/               # captured on failure
├── conftest.py                # pytest fixtures + failure hook
├── pytest.ini                 # pytest config
└── requirements.txt
```

## 🚀 Quick Start

### 1. Create & activate a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run all tests (default: Chrome, headless off)
```bash
pytest
```

### 4. Run on a different browser
```bash
pytest --browser=firefox
pytest --browser=edge
pytest --browser=chrome --headless
```

### 5. Run a single test file
```bash
pytest tests/test_home.py -v
```

### 6. View the HTML report
Open `reports/report.html` in your browser after the run.

## 📸 Screenshots on failure
Any failed test automatically saves a screenshot to `screenshots/<test_name>_<timestamp>.png` **and** embeds it inside the HTML report.

## 🧩 Extending the framework
1. Add a new page → create `pages/new_page.py` extending `BasePage`.
2. Add locators as class-level tuples: `SEARCH_BOX = (By.ID, "search")`.
3. Add a test file `tests/test_new_feature.py` — use the `driver` fixture from `conftest.py`.

## 🛠 Troubleshooting
- **Driver errors** → `webdriver-manager` auto-downloads the correct driver; ensure you have that browser installed.
- **Timeouts** → increase `EXPLICIT_WAIT` in `config/config.py`.
- **Site DOM changes** → update locators in the `pages/` module only. Tests stay untouched.
