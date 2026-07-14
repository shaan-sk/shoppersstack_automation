"""Cross-browser WebDriver factory with automatic driver management."""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager

from config.config import Config
from utils.logger import get_logger

log = get_logger("DriverFactory")


class DriverFactory:
    @staticmethod
    def get_driver(browser: str = None, headless: bool = None):
        browser = (browser or Config.DEFAULT_BROWSER).lower()
        headless = Config.HEADLESS if headless is None else headless
        log.info(f"Launching browser: {browser} (headless={headless})")

        if browser == "chrome":
            opts = webdriver.ChromeOptions()
            if headless:
                opts.add_argument("--headless=new")
            opts.add_argument("--start-maximized")
            opts.add_argument("--disable-notifications")
            opts.add_argument("--no-sandbox")
            opts.add_argument("--disable-dev-shm-usage")
            driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=opts)

        elif browser == "firefox":
            opts = webdriver.FirefoxOptions()
            if headless:
                opts.add_argument("--headless")
            driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()), options=opts)
            driver.maximize_window()

        elif browser == "edge":
            opts = webdriver.EdgeOptions()
            if headless:
                opts.add_argument("--headless=new")
            opts.add_argument("--start-maximized")
            driver = webdriver.Edge(service=EdgeService(EdgeChromiumDriverManager().install()), options=opts)

        else:
            raise ValueError(f"Unsupported browser: {browser}. Use chrome | firefox | edge.")

        driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        driver.implicitly_wait(Config.IMPLICIT_WAIT)
        return driver
