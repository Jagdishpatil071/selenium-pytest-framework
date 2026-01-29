

import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import warnings
warnings.filterwarnings("ignore", category=Warning)

# Launch Chrome Browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.implicitly_wait(10)




driver.get("https://the-internet.herokuapp.com/windows")
driver.maximize_window()


driver.find_element(By.LINK_TEXT, "Click Here").click()

wind_handles = driver.window_handles
print("Window handles are:", wind_handles)

driver.switch_to.window(wind_handles[1])


new_text = driver.find_element(By.XPATH, "//h3[normalize-space()='New Window']").text

print("new Window text are:", new_text)

driver.close()


driver.switch_to.window(wind_handles[0])

old_text = driver.find_element(By.XPATH, "//h3[normalize-space()='Opening a new window']").text

print("old_text Window text are:", old_text)


