import json
import logging

from selenium import  webdriver
from selenium.webdriver.chrome.service import Service


class BaseTest:
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s: %(message)s')
    logger = logging.getLogger(__name__)

    # def __init__(self,driver):
    #     self.driver = driver

    def setup_method(self,method):

        self.driver = webdriver.Chrome()

        #
        #
        # ser = Service(driver_path)
        #
        # logging.info("set up driver")
        #
        # driver = webdriver.Chrome(service=ser)
        #
        # self.driver = driver

        self.driver.maximize_window()
        self.driver.implicitly_wait(5)


    def teardown_method(self,method):
        self.driver.quit()