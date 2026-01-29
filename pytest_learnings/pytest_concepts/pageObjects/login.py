from selenium.webdriver.common.by import By




class LoginPage:
    def __init__(self, driver):
        # super().__init__(self, driver)
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password = (By.ID, "password")
        self.terms_btn = (By.ID, "terms")
        self.sign_in_btn = (By.ID, "signInBtn")

    def login(self, username, password):
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.terms_btn).click()
        self.driver.find_element(*self.sign_in_btn).click()



