"""This file contains frequently used utility functions"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def click_on_element(driver, by, locator, timeout: int = 10):
    """
    Generic click method
    :param driver: selenium webdriver instance
    :param by: Selenium By locator (By.ID, By.XPATH, etc.)
    :param locator: locator value
    :param timeout: explicit wait timeout
    """
    wait = WebDriverWait(driver, timeout)
    element = wait.until(
        EC.element_to_be_clickable((by, locator))
    )
    element.click()
