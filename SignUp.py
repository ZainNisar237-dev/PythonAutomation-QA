import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium import webdriver
import selenium.webdriver.chrome.service
from webdriver_manager.chrome import ChromeDriverManager


def click():
    pass


class SignUp:
    def __init__(self,driver):
        self.driver = driver

    def sign_up(self):
        driver=webdriver.Chrome(service=selenium.webdriver.chrome.service.Service(ChromeDriverManager().install()))
        driver.get("https://www.opencart.com/index.php?route=account/register")
        driver.find_element(By.ID).send_keys("testuser1")
        driver.find_element(By.CSS_SELECTOR).send_keys("test")
        driver.find_element(By.XPATH,"//input[@id='input-email']").send_keys("TestUser1@testemail.com")
        driver.find_element(By.ID,'input-country').send_keys("US")
        driver.find_element(By.NAME,'password').send_keys("testUser123")
        driver.find_element(By.XPATH,"//button[@class='btn btn-primary btn-lg hidden-xs']").click()
        return  driver





