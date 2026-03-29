from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class Checkout_Confirmation:
    def __init__(self, driver):
        self.driver = driver
        self.country_input = (By.ID,"country")
        self.country_checkbox= (By.ID,"checkbox2")
        self.success_input = (By.CSS_SELECTOR, 'form input[class="btn btn-success btn-lg"]')



    def checkout_confirm(self):
        self.driver.find_element(*self.country_input).send_keys("India")
        self.driver.find_element(*self.country_checkbox).send_keys("India")
        wait = WebDriverWait(self.driver, 10)
        wait.until(self.driver.find_element(*self.success_input).click())