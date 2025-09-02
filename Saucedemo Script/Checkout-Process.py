import time

from selenium import webdriver
from selenium.webdriver.edge.options import Options

opt= webdriver.EdgeOptions()
opt.add_experimental_option("detach",True)
driver = webdriver.Edge(opt)

driver.get('https://www.saucedemo.com/')
time.sleep(2)

#entering the username and password and click login button)

driver.find_element('xpath','//input[@id="user-name"]').send_keys("standard_user")
driver.find_element('xpath','//input[@id="password"]').send_keys("secret_sauce")
driver.find_element('xpath','//input[@id="login-button"]').click()
time.sleep(2)


# Adding 1 item in the cart

driver.find_element('xpath','//div[text()="Sauce Labs Backpack"]').click()
time.sleep(2)
driver.find_element('xpath','//button[@id="add-to-cart"]').click()
time.sleep(2)
driver.find_element('xpath','//button[@id="back-to-products"]').click()
time.sleep(2)


#goto cart verify the products click checkout

driver.find_element('xpath','//div[@id="shopping_cart_container"]').click()
time.sleep(2)
driver.find_element('xpath','//span[text()="Your Cart"]')
time.sleep(2)
driver.find_element('xpath','//button[@id="checkout"]').click()
time.sleep(2)


#Proceed to checkout, fill in details, and complete purchase

driver.find_element('xpath','//input[@id="first-name"]').send_keys("Gayathri")
time.sleep(1)
driver.find_element('xpath','//input[@id="last-name"]').send_keys("Nathan")
time.sleep(1)
driver.find_element('xpath','//input[@id="postal-code"]').send_keys("560100")
time.sleep(1)
driver.find_element('xpath','//input[@id="continue"]').click()
time.sleep(2)

driver.find_element('xpath','//button[@id="finish"]').click()
time.sleep(2)
driver.find_element('xpath','//span[text()="Checkout: Complete!"]')
time.sleep(1)
driver.find_element('xpath','//button[@id="back-to-products"]').click()
time.sleep(3)

driver.quit()







