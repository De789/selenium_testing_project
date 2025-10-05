from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_experimental_option("detach", True)

service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://www.flipkart.com")
driver.maximize_window()
try:
    element=driver.find_element(By.XPATH, "//button[contains(text(),'✕')]")
    element.click()
except:
    print("Login popup not found")
