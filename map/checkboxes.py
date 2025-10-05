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

driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

# checkboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox']")
# print("Total checkboxes:", len(checkboxes))


# for checkbox in checkboxes:
#     if checkbox.get_attribute("value")=="option3":
#         checkbox.click()
#         assert checkbox.is_selected()
#         break 

#radio Buttons 
# radio_button=driver.find_elements(By.CSS_SELECTOR,'.radioButton')
# radio_button[1].click()
# assert radio_button[2].is_selected()

#displayed text

# driver.find_element(By.ID,"displayed-text").click()
driver.find_element(By.Id,"show-textbox").click()



 

