


import json
import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pageObjects.login import LoginPage
from pageObjects.shop_page import ShopPage
from pageObjects.checkout import CheckOutAndConfirmation

test_data_path = "/Users/jagdishpatil/Desktop/selenium_practice/pytest_learnings/data/test_e2e_test.json"
with open (test_data_path) as f:
    test_data = json.load(f)

    test_list = test_data["data"]




@pytest.mark.parametrize("test_list_iteam", test_list)
# def test_e2e(browserInstance,test_list_iteam):
def test_e2(driver, test_list_iteam):
    driver = driver
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    lgn_page = LoginPage(driver)
    shop_page = ShopPage(driver)
    checkout = CheckOutAndConfirmation(driver)
    

    lgn_page.login(username=test_list_iteam["userEmail"], password=test_list_iteam["password"])
    time.sleep(5)
    shop_page.add_product_to_cart(product_name="Blackberry")
    # time.sleep(5)
    # shop_page.go_to_cart()
    # checkout.checkout()

    # checkout.enter_deleivery_address(country_name1="India")

    # print("Clicking to checkout")
    # driver.find_element(By.XPATH, "//button[@class = 'btn btn-success']").click()

    # driver.find_element(By.ID, "country").send_keys("India")
    # wait = WebDriverWait(driver, 10)
    # wait.until.EC.presence_of_element_located((By.XPATH, "//div[@class = 'checkbox checkbox-primary']"))
    # driver.find_element(By.XPATH, "//div[@class = 'checkbox checkbox-primary']").click()

    # wait.until.EC.presence_of_element_located((By.ID, "checkbox2"))
    # driver.find_element(By.ID, "checkbox2").click()

    # driver.find_element(By.XPATH, "//input[@class = 'btn btn-success btn-lg']").click()

    # sucess_text = driver.find_element(By.XPATH, "//div[@class = 'alert alert-success alert-dismissible']").text

    # print("Success text is: ", sucess_text)