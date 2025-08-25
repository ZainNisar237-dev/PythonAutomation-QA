import time

from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By


class AddProduct:
      def __init__(self,driver):
          self.driver = driver

      def add_product(self):
            time.sleep(2)
            self.driver.find_element(By.XPATH, "//a[normalize-space()='Nokia lumia 1520']").click()
            time.sleep(2)
            self.driver.find_element(By.XPATH, "//a[@class='btn btn-success btn-lg']").click()
            time.sleep(2)

            alert=Alert(self.driver)
            alert.accept()