from time import sleep

import pytest
from selenium.webdriver import Chrome,ChromeOptions
obj = ChromeOptions()
obj.add_experimental_option("detach", True)


@pytest.fixture
def driver():
    driver = Chrome(obj)
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")
    sleep(4)
    yield driver
    sleep(2)
    driver.quit()