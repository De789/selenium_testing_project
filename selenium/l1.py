# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager

# service = Service(ChromeDriverManager().install())
# driver = webdriver.Chrome(service=service)
# driver.get("https://www.selenium.dev")
# driver.quit()
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


options = Options()
options.add_experimental_option("detach", True)

# service=Service(ChromeDriverManager().install())


service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)
driver.get("https://www.flipkart.com")


# driver.get("https://www.facebook.com/")
# driver.maximize_window()
# driver.find_element(By.LINK_TEXT,"Book a Meeting").click()
# driver.find_element(By.PARTIAL_LINK_TEXT,"Meeting with").click()
# links=driver.find_elements(By.TAG_NAME,"a")
# print(len(links))\
# driver.find_element(By.CSS_SELECTOR,"input#email").send_keys("mahesh")
# tag and class name
# driver.find_element(By.CSS_SELECTOR,"input.inputtext _55r1 _6luy").send_keys("maheshpatil")

# def classname():
#         driver = webdriver.Chrome()
#         driver.get("https://www.selenium.dev/selenium/web/locators_tests/locators.html")
#         element=driver.find_element(By.CLASS_NAME,"information")
#         assert element is not None
#         assert element.tag_name=="input"
#         driver.quit()


# def css_selector():
#         driver=webdriver.Chrome()
#         driver.get("https://www.selenium.dev/selenium/web/locators_tests/locators.html")
#         element=driver.find_element(By.CSS_SELECTOR,"#fname")
#         assert element is not None
#         assert element.get_attribute.value=="Jane"
#         driver.quit()
