"""Test cases for login the amazon website"""


import json
import time
from selenium.webdriver.common.by import By

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import pytest
from WebAutomation.page_objects.Amazon.home import HomePage
from WebAutomation.utils import general_utils
from WebAutomation.utils.general_utils import click_on_element


test_data_path = "/Users/jagdishpatil/Desktop/selenium_practice/Amazon_automation/data_test/credentials.json"
with open (test_data_path) as f:
    test_data = json.load(f)

    @pytest.fixture
    def home_page(driver):
        return HomePage(driver)
    
    def test_launch_amazon_app_and_validate_home_page(home_page, driver):
        """Test login amazon website"""

        print(driver.current_url)
        print("title is", driver.title)
        # home_page.access_website()
        page_titlt = driver.title
    
        assert "Amazon.com" in page_titlt
        locator = (By.ID, "nav-logo-sprites")
    
        wait = WebDriverWait(driver, timeout=10)
        wait.until(EC.presence_of_element_located(locator))
        
        home_page.serch_product(product="Shoes")
        home_page.add_products_to_carts(product= "Women’s VL Court 3.0 Sneaker")
        home_page.go_to_cart()

        utils = general_utils(home_page)
        utils.click_on_element(home_page, element="nav-cart-count-container")

    # def test_search_button(home_page, driver):
    #     """test_search_returns_results_for_keyword"""
    #     home_page.access_website()
    #     home_page.serch_product(product="Watch")

    #     locator = (By.CSS_SELECTOR, ".s-search-results .s-result-item")
    #     wait = WebDriverWait(driver, 10)
    #     wait.until(EC.visibility_of_element_located(locator=locator))
    #     results = driver.find_elements(By.CSS_SELECTOR, ".s-search-results .s-result-item")
    #     assert len(results) > 0
    #     time.sleep(10)
        



        



    # def test_add_to_cart_visible_on_home_page(home_page):
    #     """Verify add to cart field is visible on home page"""

    #     wait = WebDriverWait(home_page.driver, 10)
    #     home_page.access_website()
    #     wait.until(EC.presence_of_element_located(home_page.add_to_cart_btn))




