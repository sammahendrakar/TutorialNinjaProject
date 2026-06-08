from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common import TimeoutException
from HomePage import HomePage

class AccountLogout:
    #locator
    lnk_continue_xpath="//a[text()='Continue']"
    #constructor
    def __init__(self,driver):
        self.driver=driver
    #Action Method
    def clickContinue(self):
        try:
            self.driver.find_element(By.XPATH,self.lnk_continue_xpath).click()
            return HomePage(self.driver)
        except TimeoutException as e:
            print("Continue button not clickable",str(e))
            return None



