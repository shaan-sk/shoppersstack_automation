from config.config import Config
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage


class TestSearch:
    def test_search_returns_results(self, driver):
        home = HomePage(driver).load()
        home.search_for(Config.SEARCH_KEYWORD)

        results = SearchResultsPage(driver)
        assert results.has_results(), f"No results for '{Config.SEARCH_KEYWORD}'"

    def test_search_empty_keyword_stays_on_site(self, driver):
        home = HomePage(driver).load()
        home.search_for(" ")
        assert "shoppersstack" in driver.current_url.lower()
