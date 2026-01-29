import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

# Launch Chrome Browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open a website 
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()


checboxes = driver.find_elements(By.XPATH, "//input[@type= 'checkbox']")

for checkbox in checboxes:
    if checkbox.get_attribute("value")== 'option2':
        checkbox.click()
        break



driver.quit()
