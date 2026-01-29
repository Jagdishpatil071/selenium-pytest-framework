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
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")
driver.maximize_window()
time.sleep(5)

storage = []

driver.find_element(By.XPATH, "//span[normalize-space()='Veg/fruit name']").click()

veggies = driver.find_elements(By.XPATH, "//tr/td[1]")

for veggie in veggies:
    veggie_name =veggie.text
    storage.append(veggie_name)

copy_veggies = storage.copy()
print("Sorted copy of veggies:", copy_veggies)

print("Veggies names are :", storage)

assert storage == copy_veggies
    




