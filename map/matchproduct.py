from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select

options = Options()
options.add_experimental_option("detach", True)

service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

driver.get("http://www.rahulshettyacademy.com/angularpractice")

driver.find_element(By.CSS_SELECTOR,"a[href*='shop']").click()
driver.maximize_window()

products=driver.find_elements(By.XPATH,"//div[@class='card h-100']")
for product in products:
    pname=product.find_element(By.XPATH,"div/h4/a").text
    if pname=="Blackberry" or pname=="Samsung Note 8":
        product.find_element(By.XPATH,"div/button").click()
driver.find_element(By.CSS_SELECTOR,"a[class*='btn-primary']").click()



