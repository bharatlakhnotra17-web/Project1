from time import sleep
class RegisterPage:

    reg_link = "xpath","//a[text()='Register']"
    gen_male = "id","gender-male"
    gen_female = "id","gender-female"
    gen_other = "id","gender-other"
    fname = "id","FirstName"
    lname = "id","LastName"
    email = "id","Email"
    pwd = "id","Password"
    c_pwd = "id","ConfirmPassword"
    regbtn = "id","register-button"

    def __init__(self, driver):
        self.driver = driver

    def click_reglink(self):
        self.driver.find_element(*RegisterPage.reg_link).click()
        sleep(2)

    def click_gender(self,gender):
        if gender =="Male":
            self.driver.find_element(*RegisterPage.gen_male).click()
            sleep(2)
        elif gender =="Female":
            self.driver.find_element(*RegisterPage.gen_female).click()
            sleep(2)
        elif gender =="Other":
            self.driver.find_element(*RegisterPage.gen_other).click()
            sleep(2)

    def enter_firstname(self,fn):
        self.driver.find_element(*RegisterPage.fname).send_keys(fn)
        sleep(2)

    def enter_lastname(self,ln):
        self.driver.find_element(*RegisterPage.lname).send_keys(ln)
        sleep(2)

    def enter_email(self,e):
        self.driver.find_element(*RegisterPage.email).send_keys(e)
        sleep(2)

    def enter_password(self,pw):
        self.driver.find_element(*RegisterPage.pwd).send_keys(pw)
        sleep(2)

    def enter_c_password(self,cpw):
        self.driver.find_element(*RegisterPage.c_pwd).send_keys(cpw)
        sleep(2)

    def click_regbtn(self):
        self.driver.find_element(*RegisterPage.regbtn).click()
        sleep(2)