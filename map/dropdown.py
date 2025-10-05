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

driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()
wait=WebDriverWait(driver,5)

#static dropdown
# dropdown=Select(driver.find_element(By.CLASS_NAME,"wHuges station ddlfromto formSelect CustomizableDD required"))
# dropdown.options.index(2)
# dropdown.select_by_value("Bhopal")


#by xpaTH
wait = WebDriverWait(driver, 10)
cities = wait.until(EC.visibility_of_all_elements_located((By.XPATH, "//li[@class='display-none']/a")))
print(len(cities))

for city in cities:
    if city=='Bhopal':
        city.click()
        break 
print(driver.find_element(By.Id,"autosuggest")) 

# by css selector 
# c=driver.find_elements(By.CSS_SELECTOR,'li.display-none a')
# print(len(c))

