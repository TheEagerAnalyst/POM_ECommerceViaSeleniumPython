from selenium.webdriver.common.by import By

class ShopPage:
    def __init__(self,driver):
        self.driver = driver
        self.add_to_cart = (By.CSS_SELECTOR, 'div.card-footer button[class="btn btn-info"]')
        self.checkout_link= (By.CSS_SELECTOR, 'li.nav-item a[class="nav-link btn btn-primary"]')
        self.checkout_page = (By.CSS_SELECTOR, 'button[class="btn btn-success"]')

#adding the product to the cart
    def add_product_to_cart(self):
        self.driver.find_element(*self.add_to_cart).click()
        self.driver.find_element(*self.checkout_link).click()

#on thee checkout page
    def added_to_cart(self):
        self.driver.find_element(*self.checkout_page).click()