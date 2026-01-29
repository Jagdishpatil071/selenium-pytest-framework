import pytest

from WebAutomation.utils.general_utils import click_on_element
from WebAutomation.page_objects.GreenCartPage.open_cart import OpenCart

from selenium.webdriver.common.by import By

# class TestOpenCartPage:
#     """Test class for GreenCart homepage tests"""

#     def test_click_cart_icon(self, driver):
#         # click_on_element(driver, By.XPATH, "//img[@alt='Cart']")
#         BasePage.click(driver, (By.XPATH, "//img[@alt='Cart']"))


from selenium.webdriver.common.by import By
from page_objects.GreenCartPage.base_page_gc import BasePage

def test_click_cart_icon(base_page):
    cart_page = OpenCart(base_page.driver)
    cart_page.open_cart()




# def test_title_contains_greencart(driver):
#     assert "GreenKart" in driver.title, "Title does not contain 'GreenKart'"

# def test_logo_displayed(driver):
#     logo = driver.find_element("xpath", "//div[@class='brand greenLogo']")
#     assert logo.is_displayed(), "Logo is not displayed on the homepage"


# def test_cart_icon_displayed(driver):
#     cart_icon = driver.find_element("xpath", "//img[@alt='Cart']")
#     assert cart_icon.is_displayed(), "Cart icon is not displayed on the homepage"

