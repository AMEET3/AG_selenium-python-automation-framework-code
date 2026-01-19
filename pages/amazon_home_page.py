#//*[@id="twotabsearchtextbox"]
#//*[@id="nav-search-submit-button"]
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from base.base_driver import BaseDriver
from utilities.utils import Utils


class amazon_home_page(BaseDriver):
    log = Utils.custom_logger()
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver

        # Locators
    Search_field = "//*[@id='twotabsearchtextbox']"
    Search_icon = "//*[@id='nav-search-submit-button']"


    def  search_item(self,text):
         self.driver.find_element(By.XPATH, self.Search_field).click()
         self.log.info(
             "clicked"
         )
         self.driver.find_element(By.XPATH, self.Search_field).send_keys(text)
         self.log.info(

             "entered"
         )
         self.driver.find_element(By.XPATH, self.Search_field).send_keys(Keys.ENTER)
         self.log.warning(
             "entered"
         )





