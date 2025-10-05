from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
options.add_argument("--log-level=3")  # Suppresses warnings
service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
no_of_rows = driver.find_elements(By.XPATH, "//table[@name='productTable']//tr[1]/th")

print(len(no_of_rows))
driver.close()
