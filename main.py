import time
from selenium.webdriver.common.by import By
from selenium import webdriver

from POM1.login import LoginPage
from POM1.shop import ShopPage

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://rahulshettyacademy.com/loginpagePractise/")
driver.maximize_window()

loginPage = LoginPage(driver)
loginPage.login()

shoppage = ShopPage(driver)
shoppage.add_product_to_cart()
shoppage.added_to_cart()

#loginpage
# driver.find_element(By.ID,"username").send_keys("rahulshettyacademy")
# driver.find_element(By.ID,"password").send_keys("Learning@830$3mK2")
# driver.find_element(By.ID,"usertype").click()
# driver.find_element(By.CSS_SELECTOR,"select.form-control option[value='stud']").click()
# driver.find_element(By.ID,"terms").click()
# driver.find_element(By.ID,"signInBtn").click()

#shoppage
# driver.find_element(By.CSS_SELECTOR, 'div.card-footer button[class="btn btn-info"]').click()
# driver.find_element(By.CSS_SELECTOR, 'li.nav-item a[class="nav-link btn btn-primary"]').click()

#checkoutpage
# driver.find_element(By.CSS_SELECTOR, 'button[class="btn btn-success"]').click()

# driver.find_element(By.ID,"country").send_keys("India")
# driver.find_element(By.ID,"checkbox2").send_keys("India")
# driver.find_element(By.CSS_SELECTOR, 'form input[class="btn btn-success btn-lg"]').click()

#Automation of this checkout flow has been complted successfully.
print("Successfully Executed")