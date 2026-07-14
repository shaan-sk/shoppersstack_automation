from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from config.config import Config
from pages.base_page import BasePage


class HomePage(BasePage):
    # Locators — adjust here if the site DOM changes
    SEARCH_BOX = (By.XPATH, "//input[@placeholder='Search for products, brands and more' or @type='search']")
    SEARCH_BUTTON = (By.XPATH, "//button[contains(@class,'search') or @type='submit']")
    LOGIN_LINK = (By.XPATH, "//a[normalize-space()='Login' or contains(@href,'login')]")
    SIGNUP_LINK = (By.XPATH, "//a[normalize-space()='Sign Up' or contains(@href,'signup')]")
    LOGO = (By.XPATH, "//img[contains(@alt,'ShoppersStack') or contains(@alt,'logo')]")
    CATEGORY_MENU = (By.XPATH, "//nav//a | //ul//li//a")

    def load(self):
        self.open(Config.BASE_URL)
        return self

    def search_for(self, keyword: str):
        self.log.info(f"Searching for: {keyword}")
        box = self.wait_visible(self.SEARCH_BOX)
        box.clear()
        box.send_keys(keyword)
        box.send_keys(Keys.ENTER)

    def go_to_login(self):
        self.click(self.LOGIN_LINK)

    def go_to_signup(self):
        self.click(self.SIGNUP_LINK)

    def is_logo_displayed(self) -> bool:
        return self.is_visible(self.LOGO, timeout=10)
