from config.config import Config
from pages.home_page import HomePage


class TestHomePage:
    def test_home_page_loads(self, driver):
        home = HomePage(driver).load()
        assert "shoppersstack" in home.get_current_url().lower(), \
            f"Unexpected URL: {home.get_current_url()}"

    def test_home_title_not_empty(self, driver):
        HomePage(driver).load()
        assert driver.title.strip() != "", "Page title is empty"

    def test_search_box_visible(self, driver):
        home = HomePage(driver).load()
        assert home.is_visible(HomePage.SEARCH_BOX, timeout=15), "Search box not visible"
