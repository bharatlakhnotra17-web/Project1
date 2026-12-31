from time import sleep

from selenium.webdriver import Keys


class CartPage:

    searchbox = "id","small-searchterms"
    searchbtn = "xpath","//input[@class='button-1 search-box-button']"

    products = "xpath","//div[@class ='product-item']"
    result = "xpath","//strong[@class ='result']"
    quantity = "xpath","//span[@class ='cart-qty']"
    shoppingcart ="xpath","//span[text()='Shopping cart']"

    addbtn = "xpath","//input[@value='Add to cart']"
    addbtn2 = "xpath","//input[@class='button-1 add-to-cart-button']"

    productName ="xpath","//a[@class ='product-name']"

    home_price = "xpath","//span[@class ='price actual-price']"
    cart_price = "xpath","//span[@class ='product-unit-price']"

    def __init__(self,driver):
        self.driver = driver

    def search_Prodcut(self,s):
        se =self.driver.find_element(*CartPage.searchbox)
        se.send_keys(s)

    def click_searchbtn(self):
        self.driver.find_element(*CartPage.searchbtn).click()
        sleep(3)

    def display_Product(self):
        items = self.driver.find_elements(*CartPage.products)
        print(len(items),"Item Should Be Displeyed")
        sleep(3)
        return len(items)

    def click_add_to_cart(self):
        self.driver.find_element(*CartPage.addbtn).click()
        sleep(3)

    def check_addbutton2(self):
        return self.driver.find_elements(*CartPage.addbtn2)

    def click_add_to_cart2(self):
        self.driver.find_element(*CartPage.addbtn2).click()
        sleep(3)

    def check_quantity(self):
        qty = self.driver.find_element(*CartPage.quantity)
        print("Cart Quenty is ",qty.text)
        sleep(2)

    def click_shoppingcart(self):
        self.driver.find_element(*CartPage.shoppingcart).click()
        sleep(2)

    def verify_product_name(self):
        name = self.driver.find_element(*CartPage.productName)
        print(name.text)
        sleep(2)

    def chceck_results(self):
        no_item =self.driver.find_element(*CartPage.result)
        print(no_item.text)
        sleep(2)

    def verify_home_price(self):
        h_p = self.driver.find_element(*CartPage.home_price)
        print(h_p.text)

    def verify_cart_price(self):
        c_p = self.driver.find_element(*CartPage.cart_price)
        print(c_p.text)


