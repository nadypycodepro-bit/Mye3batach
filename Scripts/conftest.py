from selenium.webdriver import Chrome,ChromeOptions
import pytest

@pytest.fixture
def setup():
    driver = Chrome()
    driver.get("https://demowebshop.tricentis.com/login")
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()









