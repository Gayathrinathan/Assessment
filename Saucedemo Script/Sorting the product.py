import time

from selenium import webdriver
from selenium.webdriver.support.select import Select

from selenium.webdriver.edge.options import Options

opt= webdriver.EdgeOptions()
opt.add_experimental_option("detach",True)
driver = webdriver.Edge(opt)


driver.get('https://www.saucedemo.com/')
time.sleep(2)

driver.find_element('xpath','//input[@id="user-name"]').send_keys("standard_user")
driver.find_element('xpath','//input[@id="password"]').send_keys("secret_sauce")
driver.find_element('xpath','//input[@id="login-button"]').click()
time.sleep(2)

##Sort product (at least one sort of filter)

listbox=driver.find_element('xpath','//select[@class="product_sort_container"]')
select_obj = Select(listbox)

select_obj.select_by_value('lohi')
time.sleep(2)


product_elements = driver.find_elements('xpath','(//div[@id="inventory_container"])[1]')
product_names = [product.text for product in product_elements]

if product_names == sorted(product_names, reverse=True):
    print("Products are sorted by Price (low to high):")
    for price in product_names:
        print(price)
else:
    print("Products are NOT sorted correctly by Price (low to high).")
time.sleep(3)

driver.quit()





