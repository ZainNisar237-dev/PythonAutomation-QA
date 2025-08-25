import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium import webdriver
import selenium.webdriver.chrome.service
from webdriver_manager.chrome import ChromeDriverManager
class Navigation:
      def open_site(self) -> WebDriver:
          driver=webdriver.Chrome(service=selenium.webdriver.chrome.service.Service(ChromeDriverManager().install()))
          driver.get('https://demoblaze.com/index.html')
          driver.implicitly_wait(5000)
          return driver





