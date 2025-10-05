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
driver.maximize_window()
# driver.get("https://the-internet.herokuapp.com/iframe")
# driver.maximize_window()
# driver.switch_to.frame("mce_0_ifr")
# editor=driver.find_element(By.ID,"tinymce")
# editor.click()
# editor.clear()
# editor.send_keys("Hello user")
 


driver.get("https://rahulshettyacademy.com/AutomationPractice/")
# driver.execute_script("window.scrollBy(0, document.body.scrollHeight);")

driver.execute_script("window.scrollBy(0,document.body.scrollHeight);")
driver.get_screenshot_as_file("m.png")


           



