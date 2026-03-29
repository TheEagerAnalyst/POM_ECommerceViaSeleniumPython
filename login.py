from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self,driver):
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password_input = (By.ID, "password")
        self.usertype_input = (By.ID, "usertype")
        self.select_input = (By.CSS_SELECTOR,"select.form-control option[value='stud']")
        self.terms_input = (By.ID, "terms")
        self.signInBtn = (By.ID, "signInBtn")

    def login(self):
        self.driver.find_element(*self.username_input).send_keys("rahulshettyacademy")
        #the findelementt needs two arguments not a tuple so, mainking* make tuple break
        # in two arugments and hence the find elemnets will work here.
        self.driver.find_element(*self.password_input).send_keys("Learning@830$3mK2")
        self.driver.find_element(*self.usertype_input).click()
        self.driver.find_element(*self.select_input).click()
        self.driver.find_element(*self.terms_input).click()
        self.driver.find_element(*self.signInBtn).click()
