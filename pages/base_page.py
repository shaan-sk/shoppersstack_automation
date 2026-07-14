"""Reusable Selenium wrappers. All page objects inherit from this."""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from config.config import Config
from utils.logger import get_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)
        self.log = get_logger(self.__class__.__name__)

    # ---------- Navigation ----------
    def open(self, url: str):
        self.log.info(f"Navigating to {url}")
        self.driver.get(url)

    def get_title(self) -> str:
        return self.driver.title

    def get_current_url(self) -> str:
        return self.driver.current_url

    # ---------- Waits ----------
    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_all_visible(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    # ---------- Interactions ----------
    def click(self, locator):
        self.log.info(f"Click {locator}")
        self.wait_clickable(locator).click()

    def type_text(self, locator, text: str, clear_first: bool = True):
        self.log.info(f"Type '{text}' into {locator}")
        el = self.wait_visible(locator)
        if clear_first:
            el.clear()
        el.send_keys(text)

    def get_text(self, locator) -> str:
        text = self.wait_visible(locator).text
        self.log.info(f"Text of {locator} = '{text}'")
        return text

    def get_attribute(self, locator, attr: str) -> str:
        return self.wait_present(locator).get_attribute(attr)

    def is_visible(self, locator, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_present(self, locator) -> bool:
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False

    def scroll_into_view(self, locator):
        el = self.wait_present(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", el)
        return el

    def js_click(self, locator):
        el = self.wait_present(locator)
        self.driver.execute_script("arguments[0].click();", el)

    def find_all(self, locator):
        return self.wait_all_visible(locator)
