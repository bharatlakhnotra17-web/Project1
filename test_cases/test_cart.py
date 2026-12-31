from enum import verify

from utilities.Excel_utilities import cart_data
from pages.Cart import CartPage
import pytest

@pytest.mark.parametrize("data", cart_data())
def test_cart(driver,data):

    c1 = CartPage(driver)

    c1.search_Prodcut(data)
    c1.click_searchbtn()
    count = c1.display_Product()

    if count > 0:
        c1.verify_home_price()
        c1.click_add_to_cart()
        add2 = c1.check_addbutton2()
        if len(add2) > 0 and add2[0].is_displayed():
            c1.click_add_to_cart2()

        c1.check_quantity()
        c1.click_shoppingcart()
        c1.verify_product_name()
        c1.verify_cart_price()

    else:
        c1.chceck_results()

    assert c1.home_price  == c1.cart_price, driver.save_screenshot("screenshots/cart.png")
    print("Price is Same")