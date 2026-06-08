import os
from selenium import webdriver
import pytest
from pageObjects.HomePage import HomePage
from pageObjects.AccountRegistrationPage import AccountRegistrationPage
from utilities import random_string_generator
from utilities.readProperty import ReadConfig
from testCases.conftest import setup,pytest_addoption,browser,pytest_configure,pytest_metadata,pytest_runtest_makereport
from utilities.customlogger import LogGen
import allure

@allure.severity(allure.severity_level.MINOR)
class Test_001_AccountReg:
    baseURL = ReadConfig.getURL()
    
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_account_reg(self,setup):
        self.logger=LogGen.logs()
        self.logger.info("*****Automation Test Execution Started ********")
        self.driver:webdriver.remote=setup
        self.driver.get(self.baseURL)
        self.logger.info("******Application Browser is Opened************")
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        self.logger.info("*********Application Home Page , Clicking on My Account and Register**********")
        self.hp = HomePage(self.driver)
        self.hp.clickMyAccount()
        self.hp.clickRegister()
        self.regpage = AccountRegistrationPage(self.driver)
        self.logger.info("*************Account Registration is Opened************")
        self.regpage.setFirstName("John")
        self.regpage.setLastName("Canedy")
        self.email = random_string_generator.randomstring()+"@gmail.com"
        self.regpage.setEmail(self.email)
        # self.regpage.setEmail('testttttttttttttttt@gmail.com')
        self.regpage.setTelephone("65656565")
        self.regpage.setPassword("abcxyz")
        self.regpage.setConfirmPassword("abcxyz")
        self.regpage.setPrivacyPolicy()
        self.regpage.clickContinue()
        self.logger.info("******All the account details added and click continued************")
        self.confmsg = self.regpage.getconfirmationmsg()
        #Validations
        if self.confmsg == "Your Account Has Been Created!":
            assert True
            self.logger.info("********Account Regestration succcess**************")
        else:
            self.driver.save_screenshot(os.path.abspath(os.getcwd())+"\\screenshots\\"+"test_account_reg.png")
            self.logger.info("**********Account Regestration Failed ***********")
            assert False
        self.logger.info("***********All the details added *************")
            