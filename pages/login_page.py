from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_FIELD = (By.XPATH, "//input[@type='email' or @name='email' or contains(@placeholder,'Email')]")
    PASSWORD_FIELD = (By.XPATH, "//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(.,'Login') or @type='submit']")
    ERROR_MESSAGE = (By.XPATH, "//*[contains(@class,'error') or contains(text(),'Invalid')]")

    def login(self, email: str, password: str):
        self.type_text(self.EMAIL_FIELD, email)
        self.type_text(self.PASSWORD_FIELD, password)
        self.click(self.LOGIN_BUTTON)

    def get_error(self) -> str:
        if self.is_visible(self.ERROR_MESSAGE, timeout=8):
            return self.get_text(self.ERROR_MESSAGE)
        return ""
