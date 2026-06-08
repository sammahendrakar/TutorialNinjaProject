from selenium import webdriver
from selenium.webdriver.common.by import By
from utilities.customlogger import LogGen
from utilities.readProperty import ReadConfig
from testCases.conftest import setup
from pageObjects.HomePage import HomePage
from pageObjects.LoginPage import LoginPages
import time
from pageObjects.MyAccountPage import AccountLogin
import pytest
import allure


@allure.severity(allure.severity_level.MINOR)
class Test_002_LoginAccount:
    baseURL=ReadConfig.getURL()
    emailID=ReadConfig.getEmail()
    password=ReadConfig.getPassword()

    @pytest.mark.sanity
    def test_LoginPage(self,setup):
        self.logger=LogGen.logs()
        self.logger.info("*****Automation Test Execution Started ********")
        self.driver:webdriver.remote=setup
        self.driver.get(self.baseURL)
        self.logger.info("*****Opened Application URL********")
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        time.sleep(2)
        self.logger.info("*****maximized Application URL********")
        self.hp=HomePage(self.driver)
        self.hp.clickMyAccount()
        self.logger.info("*****clicked MyAccount********")
        self.hp.clickLogin()
        time.sleep(2)
        self.logger.info("*****clicked Login********")
        self.lp=LoginPages(self.driver)
        self.lp.setEmailID(self.emailID)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        self.logger.info("*****Entered Email and Password********")
        time.sleep(2)
        self.al=AccountLogin(self.driver)
        self.logger.info("*****Account Login Page********")
        self.login_success=self.al.validateMyAccount()
        if self.login_success==True:
            assert True
            self.logger.info("*****Account Login Success********")
        else:
            self.logger.info("*****Account Login Failed********")
            assert False
        self.logger.info("*****Test Execution completed********")
        
        # self.driver.al.clickLogout()
        




        

        

        
        
        
        
        

