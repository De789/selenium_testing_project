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

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/").send_keys("ber")
driver.maximize_window()

# sum validation
prices = driver.find_elements(By.CSS_SELECTOR, "tr td:nth-child(5) p")
sum = 0
for price in prices:
    sum += int(price.text)
print("Sum of product prices:", sum)

# get total amount
total_amt_elem = driver.find_element(By.CSS_SELECTOR, ".totAmt")
total_amt = int(total_amt_elem.text)
print("Displayed Total Amount:", total_amt)

# validation
assert sum == total_amt
print("✅ Validation successful! Sum matches total amount.")
