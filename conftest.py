"""Pytest fixtures + failure hooks (screenshots, HTML embedding)."""
import os
import time
import pytest

from utils.driver_factory import DriverFactory
from utils.logger import get_logger

log = get_logger("conftest")

SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(SCREENSHOT_DIR, exist_ok=True)


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                     help="Browser: chrome | firefox | edge")
    parser.addoption("--headless", action="store_true", default=False,
                     help="Run browser in headless mode")


@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    drv = DriverFactory.get_driver(browser=browser, headless=headless)
    request.node._driver = drv  # accessed in the failure hook
    yield drv
    try:
        drv.quit()
    except Exception as e:
        log.warning(f"Error quitting driver: {e}")


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """Capture a screenshot on failure and embed it in the pytest-html report."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        drv = getattr(item, "_driver", None)
        if drv is None:
            return
        ts = time.strftime("%Y%m%d_%H%M%S")
        filename = f"{item.name}_{ts}.png"
        path = os.path.join(SCREENSHOT_DIR, filename)
        try:
            drv.save_screenshot(path)
            log.error(f"❌ Test failed — screenshot saved: {path}")
        except Exception as e:
            log.error(f"Could not save screenshot: {e}")
            return

        # Embed into pytest-html report if plugin is loaded
        try:
            from pytest_html import extras
            rel = os.path.relpath(path, start=os.path.dirname(os.path.abspath(__file__)))
            extra = getattr(report, "extra", [])
            extra.append(extras.image(rel))
            extra.append(extras.url(drv.current_url))
            report.extra = extra
        except Exception:
            pass
