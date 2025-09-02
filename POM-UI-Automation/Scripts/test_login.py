from POM.login import Login
from generic_utilities.excel_utility import excel_data

locators = excel_data('login')

def test_login(browser_setup):
    l = Login(browser_setup)
    l.click_on_login()
    l.enter_login_username(locators['username'])
    l.enter_login_pwd(locators['pwd'])

