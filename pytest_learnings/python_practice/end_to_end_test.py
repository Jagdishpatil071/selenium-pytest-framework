import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC




# Create Chrome options
chrome_options = Options()
chrome_options.add_argument("--start-maximized")

# Create Service object
service_obj = Service()

# Launch Chrome Browser
driver = webdriver.Chrome(service=service_obj, options=chrome_options)
driver.implicitly_wait(2)
chrome_options.add_argument("--ignore-certificate-errors")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])


# Open a website 
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()

driver.find_element(By.XPATH,"//a[normalize-space()='Shop']").click()

products = driver.find_elements(By.XPATH, "//div[@class = 'card h-100']")
for product in products:
    product_name = product.find_element(By.XPATH, "div/h4/a").text
    if product_name ==  "Blackberry":
        product.find_element(By.XPATH, "div/button").click()

driver.find_element(By.XPATH, "//a[@class = 'nav-link btn btn-primary']").click()

driver.find_element(By.XPATH, "//button[@class = 'btn btn-success']").click()

driver.find_element(By.ID, "country").send_keys("Ind")
wait = WebDriverWait(driver, 10)
wait.until(EC.presence_of_element_located((By.XPATH, "//div[@class = 'checkbox checkbox-primary']")))
time.sleep(10)



driver.find_element(By.XPATH, "//div[@class = 'checkbox checkbox-primary']").click()
time.sleep(10)
driver.find_element(By.ID, "checkbox2").click()

driver.find_element(By.XPATH, "//input[@class = 'btn btn-success btn-lg']").click()

sucess_text = driver.find_element(By.XPATH, "//div[@class = 'alert alert-success alert-dismissible']").text

print("Success text is: ", sucess_text)


driver.close()