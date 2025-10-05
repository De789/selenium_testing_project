from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver import ActionChains


options = Options()
options.add_experimental_option("detach", True)

chrome_options=webdriver.ChromeOptions()
chrome_options.add_argument("headless")
chrome_options.add_argument("--ignore-certificate-errors")


service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

# Example: Get all rows of a table
rows=driver.find_elements(By.XPATH,"//table[@id='product]/tbody/tr")
first_col = []
for row in rows:
    col=row.find_element(By.XPATH,"./td[1]").text
    first_col.append(col)

print("Original UI order:", first_col)

#list sorted
sorted_list = sorted(first_col)

# Click on header (assume it's clickable)
driver.find_element(By.XPATH, "//table[@id='product']/thead/tr/th[1]").click()

# Re-fetch rows after sort
rows_sorted_ui = driver.find_elements(By.XPATH, "//table[@id='product']/tbody/tr")
ui_sorted = [row.find_element(By.XPATH, "./td[1]").text for row in rows_sorted_ui]

# Compare with Python sorted
assert ui_sorted == sorted_list
print("Sorting validated successfully!")
