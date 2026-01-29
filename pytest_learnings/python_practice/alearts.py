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

driver.find_element(By.XPATH, "//input[@id='name']").send_keys("Jagdish")

driver.find_element(By.XPATH, "//input[@id='alertbtn']").click()
time.sleep(5)

aleart = driver.switch_to.alert
alt_text = aleart.text
print("Alert text ", alt_text)


assert "Jagdish" in alt_text

aleart.accept()





driver.quit()
