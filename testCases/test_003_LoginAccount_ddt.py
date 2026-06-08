from selenium import webdriver
from pageObjects.HomePage import HomePage
from pageObjects.LoginPage import LoginPages
from pageObjects.MyAccountPage import AccountLogin
#from testCases.conftest import setup
from utilities.readProperty import ReadConfig
from utilities.customlogger import LogGen
import time
from utilities import XLUtils
import pytest
import allure

@allure.severity(allure.severity_level.MINOR)
class Test_003_LoginPageDDT:

    baseURL=ReadConfig.getURL()
    filepath=ReadConfig.getFilePath()

    @pytest.mark.regression
    def test_003_LoginPageDDT(self,setup):
        self.logger=LogGen.logs()
        self.driver:webdriver.remote=setup
        self.logger.info("******Openining Application URL******")
        self.driver.get(self.baseURL)
        time.sleep(3)
        self.driver.maximize_window()
        self.logger.info("******Application Page Opened******")
        self.driver.implicitly_wait(10)
        self.logger.info("******Application Home Page******")
        self.hp=HomePage(self.driver)
        self.hp.clickMyAccount()
        self.hp.clickLogin()
        self.logger.info("******Entered login page******")
        time.sleep(2)
        self.lp=LoginPages(self.driver)
        rows=XLUtils.getRowCount(self.filepath,'Sheet1')
        print("Number of rows :",rows)
        time.sleep(2)
        for r in range(2,rows+1):
            self.email=XLUtils.readData(self.filepath,'Sheet1',r,1)
            print("Row data :",self.email)
            self.logger.info("******Enter email******")
            self.lp.setEmailID(self.email)
            self.password=XLUtils.readData(self.filepath,'Sheet1',r,2)
            print("Col data :",self.password)
            self.logger.info("******Enter password******")
            self.lp.setPassword(self.password)
            self.lp.clickLogin()
            self.logger.info("******Enter password******")
            time.sleep(2)
            self.ap=AccountLogin(self.driver)
            self.validation=self.ap.validateMyAccount()
            while self.validation==True:
                self.logger.info("******Account Login success******")
                XLUtils.writeData(self.filepath,'Sheet1',r,4,'Valid')
                self.ap.clickLogout()
                self.logger.info("******Account Logout successfully******")
                self.hp.clickMyAccount()
                self.hp.clickLogin()
                break

            if self.validation==False:
                self.logger.info("******Account Login Failed******")
                XLUtils.writeData(self.filepath,'Sheet1',r,4,'Invalid')
                self.hp.clickMyAccount()
                self.hp.clickLogin()
            else:
                pass

            




        



        
        
        

