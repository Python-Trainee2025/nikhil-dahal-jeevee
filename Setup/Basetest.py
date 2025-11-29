import json
import logging

from selenium import  webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s: %(message)s')
logger = logging.getLogger(__name__)
class BaseTest:


    # def __init__(self,driver):
    #     self.driver = driver

    def setup_method(self,method):

        # self.driver = webdriver.Chrome()
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-popup-blocking")
        chrome_options.add_argument("--disable-infobars")
        chrome_options.add_argument("guest")
        prefs = {

            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection_enabled": False

        }
        chrome_options.add_experimental_option("prefs", prefs)

        driver = webdriver.Chrome(options=chrome_options)
        self.driver = driver
        self.driver.maximize_window()
        #
        #
        # ser = Service(driver_path)
        #
        # logging.info("set up driver")
        #
        # driver = webdriver.Chrome(service=ser)
        #
        # self.driver = driver

        self.driver.implicitly_wait(5)


    def teardown_method(self,method):
        self.driver.quit()