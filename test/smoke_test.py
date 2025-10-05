import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time 


options = Options()
options.add_experimental_option("detach", True)
# service=Service(ChromeDriverManager().install())
service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
# driver = webdriver.Chrome(service=service, options=options)
# driver.get("https://www.flipkart.com")

@pytest.fixture()
def setup():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.sleep(10)
    driver.quit()


def test_login(setup):
    driver=setup
    driver.get("https://the-internet.herokuapp.com/login")

    # Login
    driver.find_element(By.Id,"username").send_keys(" tomsmith")
    driver.find_element(By.Id,"password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR,"button-radius").click()

    # Verify login success
    assert "Secure Area" in driver.page_source

def test_smoke_logout(setup):
    driver = setup
    driver.get("https://the-internet.herokuapp.com/login")

    # Login
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button.radius").click()

    # Logout
    driver.find_element(By.CSS_SELECTOR, "a.button.secondary.radius").click()

    # Verify back on login page
    assert "Login Page" in driver.page_source
