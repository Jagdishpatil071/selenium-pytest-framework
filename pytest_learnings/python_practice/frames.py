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


# Open a website 
driver.get("https://the-internet.herokuapp.com/iframe")
driver.maximize_window()

# parent_data = driver.find_element(By.XPATH, "//h3[normalize-space()='An iFrame containing the TinyMCE WYSIWYG Editor']").text
# print("Parant frame information is :", parent_data)


driver.switch_to.frame(0)

frame_data = driver.find_element(By.XPATH, "//p[normalize-space()='Your content goes here.']").text
print("Frame text is :", frame_data)
driver.find_element(By.XPATH, "//p[normalize-space()='Your content goes here.']").clear()

# driver.find_element(By.XPATH, "//p[normalize-space()='Your content goes here.']").send_keys("Hi jagdish")


# driver.switch_to.parent_frame()


# parent_data = driver.find_element(By.XPATH, "//h3[normalize-space()='An iFrame containing the TinyMCE WYSIWYG Editor']").text
# print("Parant frame information is :", parent_data)
