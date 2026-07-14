"""End-to-end user journey: open site -> search -> open product -> attempt add-to-cart."""
import pytest
from config.config import Config
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage


class TestEndToEnd:
    def test_browse_search_and_open_product(self, driver):
        # 1. Open home
        home = HomePage(driver).load()
        assert home.is_visible(HomePage.SEARCH_BOX, timeout=15)

        # 2. Search
        home.search_for(Config.SEARCH_KEYWORD)
        results = SearchResultsPage(driver)
        if not results.has_results():
            pytest.skip(f"No products found for keyword '{Config.SEARCH_KEYWORD}'")

        # 3. Open first product
        results.open_first_result()

        # 4. Validate product page
        product = ProductPage(driver)
        assert product.is_visible(ProductPage.PRODUCT_TITLE, timeout=15), \
            "Product title did not load"

        # 5. Attempt add-to-cart (may require login — soft-check)
        if product.is_visible(ProductPage.ADD_TO_CART, timeout=5):
            product.add_to_cart()
