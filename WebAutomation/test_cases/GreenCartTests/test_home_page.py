import time
import pytest

from WebAutomation.page_objects.GreenCartPage.open_cart import OpenCart
from WebAutomation.utils.general_utils import click_on_element

from selenium.webdriver.common.by import By


from selenium.webdriver.common.by import By
from page_objects.GreenCartPage.open_cart import OpenCart

# def test_title_contains_greencart(driver):
#     assert "GreenKart" in driver.title, "Title does not contain 'GreenKart'"

# def test_click_cart_icon(self, OpenCart):
#     cart_page = OpenCart(OpenCart)

#     self.search_product("Cucumber")
#     time.sleep(13)

def test_search_product(driver):
    cart_page = OpenCart(driver)
    cart_page.search_product("Cucumber")

    name = driver.find_element(By.XPATH, "//h4[@class='product-name']").get_attribute("product-name")
    print("name of product: " ,name)



    time.sleep(10)


# def test_click_cart_icon(OpenCart):
#     cart_page = OpenCart(OpenCart)

#     cart_page.search_product("Cucumber")
#     time.sleep(10)


