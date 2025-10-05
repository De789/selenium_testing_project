from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
import time 


options = Options()
options.add_experimental_option("detach", True)

service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)
name='Mahesh'
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()

# driver.find_element(By.CSS_SELECTOR,'.search-keyword').send_keys('ber')
# time.sleep(5)

# no_of_elements=driver.find_elements(By.XPATH,"//div[@class='products']/div")
# count=len(no_of_elements)
# assert count >2
# print("counts are :",count)