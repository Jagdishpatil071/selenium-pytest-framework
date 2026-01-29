import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# Create Chrome options
chrome_options = Options()
chrome_options.add_argument("--start-maximized")

# Create Service object
service_obj = Service()

# Launch Chrome Browser
driver = webdriver.Chrome(service=service_obj, options=chrome_options)
driver.implicitly_wait(2)
chrome_options.add_argument("--ignore-certificate-errors")

# Open a website 
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

driver.execute_script("window.scrollBy(0, document.body.scrollHeight);")

driver.get_screenshot_as_file("Test_screenshot.png")




