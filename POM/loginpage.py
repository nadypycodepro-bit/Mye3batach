from selenium.webdriver.common.by import By

email = (By.CSS_SELECTOR,"#Email")
Password = (By.CSS_SELECTOR,"#Password")
login_btn = (By.CSS_SELECTOR,".button-1.login-button")

class LoginPage:
    def __init__(self,driver):
        self.driver = driver

    def email_text_field(self,un):
        self.driver.find_element(*email).send_keys(un)
    def password_text_field(self,pwd):
        self.driver.find_element(*Password).send_keys(pwd)
    def login_btn(self):
        self.driver.find_element(*login_btn).click()




