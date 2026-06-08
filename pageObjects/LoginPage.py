from selenium import webdriver
from selenium.webdriver.common.by import By

class LoginPages:
#Locators
    txtbox_email_name="email"
    txtbox_password_name="password"
    btn_login_xpath="//input[@type='submit']"

    #constructor
    def __init__(self,driver):
        self.driver = driver
    #action_methods
    def setEmailID(self,email):
        self.driver.find_element(By.NAME,self.txtbox_email_name).send_keys(email)
    
    def setPassword(self,password):
        self.driver.find_element(By.NAME,self.txtbox_password_name).send_keys(password)
    
    def clickLogin(self):
        self.driver.find_element(By.XPATH,self.btn_login_xpath).click()
