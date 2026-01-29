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
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()

driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber")
time.sleep(5)


my_list = []
actual_list = []

results = driver.find_elements(By.XPATH, "//div[@class= 'products']/div")

for result in results:
    my_list.append(result.find_element(By.XPATH, "h4").text)
    result.find_element(By.XPATH, "div/button").click()

print("Actual list is :", my_list)


driver.find_element(By.XPATH, "//img[@alt='Cart']").click()
driver.find_element(By.XPATH, "//button[normalize-space()='PROCEED TO CHECKOUT']").click()


prices = driver.find_elements(By.CSS_SELECTOR, "tr td:nth-child(5) p")
sum = 0 

for price in prices:
    product_price = price.text
    print("Price of product is :", product_price)
    sum = sum + int(product_price)

print("Total of products:", sum)

total_amount = driver.find_element(By.CSS_SELECTOR, ".totAmt").text
print ("TOttal bill is:", total_amount)

assert sum == total_amount


driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")

driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()
wait = WebDriverWait(driver, 10)
wait.until(EC.presence_of_element_located((By.XPATH, "//span[@class='promoInfo']")))

promo_code = driver.find_element(By.XPATH, "//span[@class='promoInfo']").text

print("Promo code : ", promo_code)










