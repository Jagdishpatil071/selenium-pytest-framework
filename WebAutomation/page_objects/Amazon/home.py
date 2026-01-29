import time
from selenium.webdriver.common.by import By

from WebAutomation.page_objects.Amazon import base_page



class HomePage:
    """Class for home page objects"""

    def __init__(self, driver):
        """Init function"""
        self.driver = driver
        self.serch_panel = (By.ID, "twotabsearchtextbox")
        self.serch_button = (By.ID, "nav-search-submit-button")
        self.access_website_btn = (By.XPATH, "//button[@class= 'a-button-text']")
        self.cart_btn = (By.ID, "nav-cart-count")
        self.add_to_cart_btn = (By.ID, "add-to-cart-button")



    def serch_product(self, product):
        """Helper function for serch product"""
        self.driver.find_element(*self.serch_panel).send_keys(product)
        self.driver.find_element(*self.serch_button).click()

    # def access_website(self):
    #     """Access website if prompt on screen"""
    #     self.driver.find_element(*self.access_website_btn).click()

    def add_products_to_carts(self, product):
        """Click on product passed at runtime"""
        dynamic_xpath = (By.XPATH, f"//span[normalize-space()='{product}']")
        self.driver.find_element(*dynamic_xpath).click()
        self.driver.find_element(*self.add_to_cart_btn).click()
    
    def go_to_cart(self):
        """Helper function to go to the cart"""

        
        self.driver.find_element(*self.cart_btn).click()
        


    