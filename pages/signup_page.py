from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SignupPage(BasePage):
    FIRST_NAME = (By.XPATH, "//input[contains(@name,'first') or contains(@placeholder,'First')]")
    LAST_NAME = (By.XPATH, "//input[contains(@name,'last') or contains(@placeholder,'Last')]")
    EMAIL = (By.XPATH, "//input[@type='email']")
    PASSWORD = (By.XPATH, "//input[@type='password']")
    PHONE = (By.XPATH, "//input[@type='tel' or contains(@name,'phone')]")
    SUBMIT = (By.XPATH, "//button[contains(.,'Sign Up') or contains(.,'Register') or @type='submit']")

    def fill_form(self, first, last, email, password, phone=""):
        self.type_text(self.FIRST_NAME, first)
        self.type_text(self.LAST_NAME, last)
        self.type_text(self.EMAIL, email)
        self.type_text(self.PASSWORD, password)
        if phone and self.is_visible(self.PHONE, timeout=3):
            self.type_text(self.PHONE, phone)

    def submit(self):
        self.click(self.SUBMIT)
