from pages.LoginPage import Login
from utilities.Excel_utilities import login_data
import pytest


@pytest.mark.parametrize("username,password", login_data())
def test_login(driver,username, password):

    l1 = Login(driver)
    l1.click_loginLink()
    l1.enter_username(username)
    l1.enter_password(password)
    l1.click_chekbox()  
    l1.click_loginbtn()

    assert driver.current_url == 'https://demowebshop.tricentis.com/',driver.save_screenshot("screenshots/login.png")
    print("Login Successfully")

