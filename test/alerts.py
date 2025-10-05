import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time 
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait


options = Options()
options.add_experimental_option("detach", True)
# service=Service(ChromeDriverManager().install())
service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)


#broweser code
url="https://www.w3schools.com/jsref/tryit.asp?filename=tryjsref_alert"
driver.get(url)
# ✅ Fix here (By.ID instead of By.Id)
WebDriverWait(driver,30).until(ec.frame_to_be_available_and_switch_to_it((By.ID,"iframeResult")))

# button xpath
btn_path = driver.find_element(By.XPATH,"//html/body/button")
btn_path.click()

time.sleep(2)
alert = driver.switch_to.alert
alert.accept()
