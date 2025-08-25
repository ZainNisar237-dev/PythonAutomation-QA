import pytest
from pytest import mark

from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

driver: WebDriver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))



driver.get("https://candymapper.com/")
@pytest.mark.skip(reason="dont run this test")
def test_login():

 element = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CLASS_NAME, "x-el x-el-img c1-1 c1-2 c1-4 c1-1v c1-1r c1-1s c1-1b c1-1c c1-1m c1-c8 c1-b2 c1-b3 c1-b c1-c c1-d c1-e c1-f c1-g"))
)

input('Press enter to continue')


def sub (a,b):
    return a-b

def text_sub():
    print(sub (5,1))