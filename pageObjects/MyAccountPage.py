from selenium.webdriver.common.by import By
class AccountLogin:
#locator
    lnk_logout_xpath="//aside[@id='column-right']//a[text()='Logout']"
    txt_myaccount_xpath="//h2[text()='My Account']"
    txt_search_name="search"
    

    #constructor
    def __init__(self,driver):
        self.driver=driver
    
    #action method
    def clickLogout(self):
        self.driver.find_element(By.XPATH,self.lnk_logout_xpath).click()
    
    def validateMyAccount(self):
        try:
            return self.driver.find_element(By.XPATH,self.txt_myaccount_xpath).is_displayed()
        except:
            return False
        
    def searchProduct(self,product):
        self.driver.find_element(By.NAME,self.txt_search_name).send_keys(product)