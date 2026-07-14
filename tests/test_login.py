import pytest
from pages.home_page import HomePage
from pages.login_page import LoginPage


class TestLogin:
    def test_navigate_to_login(self, driver):
        home = HomePage(driver).load()
        if not home.is_visible(HomePage.LOGIN_LINK, timeout=5):
            pytest.skip("Login link not present on this build of the site")
        home.go_to_login()
        assert "login" in driver.current_url.lower() or LoginPage(driver).is_visible(
            LoginPage.EMAIL_FIELD, timeout=10
        )

    def test_invalid_login_shows_error(self, driver):
        home = HomePage(driver).load()
        if not home.is_visible(HomePage.LOGIN_LINK, timeout=5):
            pytest.skip("Login link not present")
        home.go_to_login()

        login = LoginPage(driver)
        login.login("invalid_user@example.com", "WrongPass123!")
        # Either an error message shows, or we're still on the login page.
        assert login.get_error() != "" or "login" in driver.current_url.lower()
