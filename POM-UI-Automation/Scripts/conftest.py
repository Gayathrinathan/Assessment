import time
import pytest

from selenium import webdriver

@pytest.fixture()
def browser_setup():
    driver = webdriver.Chrome()
    # driver = webdriver.Edge()

    driver.get('https://www.saucedemo.com/')
    time.sleep(2)
    yield driver
    driver.close()

