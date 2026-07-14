from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SearchResultsPage(BasePage):
    RESULT_CARDS = (By.XPATH, "//div[contains(@class,'product') or contains(@class,'card')]")
    RESULT_TITLES = (By.XPATH, "//div[contains(@class,'product')]//h3 | //a[contains(@href,'product')]")
    NO_RESULTS = (By.XPATH, "//*[contains(text(),'No results') or contains(text(),'not found')]")

    def get_results_count(self) -> int:
        if self.is_visible(self.RESULT_CARDS, timeout=10):
            return len(self.driver.find_elements(*self.RESULT_CARDS))
        return 0

    def has_results(self) -> bool:
        return self.get_results_count() > 0

    def open_first_result(self):
        self.wait_all_visible(self.RESULT_TITLES)[0].click()
