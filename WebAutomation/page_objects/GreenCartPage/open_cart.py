from selenium.webdriver.common.by import By
from WebAutomation.page_objects.GreenCartPage.base_page_gc import BasePage


class OpenCart(BasePage):
    """Page Object for Open Cart / Home Page"""

    def __init__(self, driver):
        super().__init__(driver)

        # Locators
        self.search_panel = (By.XPATH, "//input[@placeholder='Search for Vegetables and Fruits']")
        self.search_button = (By.XPATH, "//button[@type='submit']")
        self.cart_icon = (By.XPATH, "//img[@alt='Cart']")
        self.add_to_cart_btn = (By.ID, "add-to-cart-button")

    def search_product(self, product: str):
        """Search for a product"""
        self.type(self.search_panel, product)
        self.click(self.search_button)

    def add_product_to_cart(self, product: str):
        """Click on product and add it to cart"""
        product_xpath = (By.XPATH, f"//span[normalize-space()='{product}']")
        self.click(product_xpath)
        self.click(self.add_to_cart_btn)

    def open_cart(self):
        """Open cart page"""
        self.click(self.cart_icon)
