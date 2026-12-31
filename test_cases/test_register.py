from pages.Register import RegisterPage
import pytest
from utilities.Excel_utilities import reg_data

@pytest.mark.parametrize("gender,fname,lanme,email,password,c_password",reg_data())
def test_register(driver,gender,fname,lanme,email,password,c_password):

    reg=RegisterPage(driver)
    reg.click_reglink()
    reg.click_gender(gender)
    reg.enter_firstname(fname)
    reg.enter_lastname(lanme)
    reg.enter_email(email)
    reg.enter_password(password)
    reg.enter_c_password(c_password)
    reg.click_regbtn()

    assert driver.current_url == 'https://demowebshop.tricentis.com/registerresult/1',driver.save_screenshot("screenshots/register.png")
    print("Register Successfully")