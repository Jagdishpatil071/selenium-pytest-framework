from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys


class CheckOutAndConfirmation:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_btn = (By.XPATH,"//button[@class = 'btn btn-success']")
        self.country_name = (By.ID, "country")
        self.checkbox = (By.ID, "//div[@class = 'checkbox checkbox-primary']")

    def checkout(self):
        """Helper function for checkout"""
        self.driver.find_element(*self.checkout_btn).click()
    

    def enter_deleivery_address(self, country_name1):
        print("Entering the country name")
        # self.driver.find_element(*self.country_name).send_keys(country_name1)
        self.driver.find_element(*self.country_name).send_keys(country_name1 + Keys.ENTER)
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located(self.checkbox))
        self.driver.find_element(*self.checkbox).click()



        # wait = WebDriverWait(driver, 10)
     

        # wait.until.EC.presence_of_element_located((By.ID, "checkbox2"))
        # driver.find_element(By.ID, "checkbox2").click()

        # driver.find_element(By.XPATH, "//input[@class = 'btn btn-success btn-lg']").click()

        # sucess_text = driver.find_element(By.XPATH, "//div[@class = 'alert alert-success alert-dismissible']").text

        # print("Success text is: ", sucess_text)