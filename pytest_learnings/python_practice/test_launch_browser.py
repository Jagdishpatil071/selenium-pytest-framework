import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

# Launch Chrome Browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open a website 
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()

# driver.find_element(By.ID, "username").send_keys("rahulshettyacademy")
# driver.find_element(By.ID, "password").send_keys("learning")

# dropdown = Select(driver.find_element(By.XPATH, "//select[@class='form-control']"))
# dropdown.select_by_index(2)

# driver.find_element(By.ID, "terms").click()

# driver.find_element(By.ID, "signInBtn").click()

# time.sleep(5)

# page_title = driver.title
# print("Page title is :", page_title)


driver.find_element(By.ID, "autosuggest").send_keys("IND")
time.sleep(3)


countries = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")
print(len(countries))
for country in countries:
    if country.text == "India":
        country.click()
        time.sleep(2)
        break


get_country= driver.find_element(By.ID, "autosuggest").get_attribute("value")
print("country name :", get_country)

assert get_country == "India" 




driver.quit()
