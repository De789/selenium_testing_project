from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


options = Options()
options.add_experimental_option("detach", True)
options.add_argument("--log-level=3")  # Suppresses warnings
service = Service(r"C:\Users\mahes\driver\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

driver.get("https://www.selenium.dev/selenium/web/locators_tests/locators.html")
# element=driver.find_element(By.Id,"fname")
# assert element is not None
# assert element.get_attribute('value')=="Jane"
# driver.quit()


# link=driver.find_element(By.LINK_TEXT,"Selenium Official Page")
# assert link is not None
# assert link.get_attribute('href')=='www.selenium.dev'
# link.quit()


# link=driver.find_element(By.PARTIAL_LINK_TEXT,"Seleniu")
# assert link is not None
# assert link.get_attribute('href')=="https://www.selenium.dev/"
# link.quit()

# x=driver.find_element(By.XPATH,"//input[@value="f"]")
# assert x.get_attribute("type").lower()=="radio"
# x.quit()

# def x_path():
#     driver = webdriver.Chrome()
#     driver.get("https://www.selenium.dev/selenium/web/locators_tests/locators.html")
#     element=driver.find_element(By.XPATH,"//input[@value="f"]")
#     assert element is not None
#     assert element.get_attribute("type").lower=="radio"
#     driver.quit()


def tag_name():
    driver = webdriver.Chrome()
    driver.get("https://www.selenium.dev/selenium/web/locators_tests/locators.html")
    element = driver.find_element(By.TAG_NAME, "a")
    assert element is not None
    assert element.get_attribute("a") == "https://www.selenium.dev"
    element.quit()


if __name__ == "__main__":
    tag_name()
