# conftest.py
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

from page_objects.GreenCartPage.base_page_gc import BasePage

@pytest.fixture
def base_page(driver):
    return BasePage(driver)

@pytest.fixture(scope="function")
def driver():
    options = ChromeOptions()

    selenium_profile = os.path.expanduser("~/chrome_selenium_profile")

    options.add_argument(f"--user-data-dir={selenium_profile}")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
    yield driver
    driver.quit()