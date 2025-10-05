from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_experimental_option("detach", True)

service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://jqueryui.com/datepicker/")
driver.maximize_window()

# Switch to the iframe
driver.switch_to.frame(driver.find_element(By.TAG_NAME, "iframe"))

# Open the datepicker
driver.find_element(By.ID, "datepicker").click()

month = "October"
year = "2025"
date = "1"

# Navigate to correct month/year
while True:
    month_picker = driver.find_element(By.CLASS_NAME, "ui-datepicker-month").text
    year_picker = driver.find_element(By.CLASS_NAME, "ui-datepicker-year").text
    
    if month == month_picker and year == year_picker:
        break
    else:
        driver.find_element(By.XPATH, '//*[@id="ui-datepicker-div"]/div/a[2]/span').click()
        time.sleep(0.3)

# Select the date
dates = driver.find_elements(By.XPATH, "//*[@id='ui-datepicker-div']//table/tbody/tr/td/a")
for d in dates:
    if d.text == date:
        d.click()
        break
