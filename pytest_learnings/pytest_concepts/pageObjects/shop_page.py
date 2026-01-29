from selenium.webdriver.common.by import By



class ShopPage:
    def __init__(self, driver):
        """Constructor """
        # super.__init__(driver)
        self.driver = driver
        self.shop_link = (By.XPATH, "//a[normalize-space()='Shop']")
        self.products = (By.XPATH, "//div[@class = 'card h-100']")
        self.cart = (By.XPATH, "//a[@class = 'nav-link btn btn-primary']")



    def add_product_to_cart(self, product_name):
        self.driver.find_element(*self.shop_link).click()
        print("Succesfully clicked on Shop button")
        products = self.driver.find_elements(*self.products)
        for product in products:
            productName = product.find_element(By.XPATH, "div/h4/a").text
            if productName ==  product_name:
                print("Products are:", productName)
                product.find_element(By.XPATH, "div/button").click()

    def go_to_cart(self):
        """Helper function to go to cart"""
        self.driver.find_element(*self.cart).click()
        print("Succesfully gone to the cart")
