from time import sleep

from POM.loginpage import LoginPage

def test_TC1(setup):
    driver = setup
    login = LoginPage(driver)
    login.email_text_field("nadim07@gmail.com")
    login.password_text_field("Nadim@2323")
    login.login_btn()
    print(driver.title)
    sleep(3)
    print("Hello World")


