from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.add_experimental_option("detach", True)

service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

driver.get("https://www.facebook.com/")

wait=WebDriverWait(driver,10)
# login_btn=wait.untill(EC.element_to_be_clickable((By.Name,"login"))).send_keys('mahesh')
# login_btn.click()

# welcome=driver.find_element(By.Id,"facebook").text
# print(welcome)


x=driver.find_element(By.CLASS_NAME,'//').text
print(x)
 
