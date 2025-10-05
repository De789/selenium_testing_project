from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_experimental_option("detach", True)

service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.maximize_window()

# locate the search box and send keys
search_box = driver.find_element(By.CSS_SELECTOR, "input.search-keyword")
search_box.send_keys("ber")
time.sleep(4)
actual_list=['Cucumber - 1 Kg','Raspberry - 1/4 Kg','Strawberry - 1/4 Kg']
expected_list=[]


results=driver.find_elements(By.XPATH,"//div/[@class='products']/div")
count=len(results)
print("count :",count)

h_4_class=driver.find_elements(By.XPATH,"h4").text
for result in results:
    expected_list.append(h_4_class)
    result.find_elements(By.XPATH,"div/button").click()
print(result)
print(expected_list)