from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    PRODUCT_TITLE = (By.XPATH, "//h1 | //div[contains(@class,'title')]")
    PRICE = (By.XPATH, "//*[contains(@class,'price')]")
    ADD_TO_CART = (By.XPATH, "//button[contains(.,'Add to Cart') or contains(.,'ADD TO CART')]")
    BUY_NOW = (By.XPATH, "//button[contains(.,'Buy Now') or contains(.,'BUY NOW')]")

    def get_title(self) -> str:
        return self.get_text(self.PRODUCT_TITLE)

    def add_to_cart(self):
        self.scroll_into_view(self.ADD_TO_CART)
        self.click(self.ADD_TO_CART)
