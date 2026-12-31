from time import sleep

class Login:

    login_link = "xpath","//a[text()='Log in']"
    uname = "id","Email"
    pwd = "id","Password"
    check_box = "id","RememberMe"
    loginbtn = "xpath","//input[@class ='button-1 login-button']"

    def __init__(self, driver):
        self.driver = driver

    def click_loginLink(self):
        self.driver.find_element(*Login.login_link).click()
        sleep(2)

    def enter_username(self,un):
        self.driver.find_element(*Login.uname).send_keys(un)
        sleep(2)

    def enter_password(self,pw):
        self.driver.find_element(*Login.pwd).send_keys(pw)
        sleep(2)

    def click_chekbox(self):
        self.driver.find_element(*Login.check_box).click()
        sleep(2)

    def click_loginbtn(self):
        self.driver.find_element(*Login.loginbtn).click()
        sleep(4)