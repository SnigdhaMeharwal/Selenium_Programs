import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/")
time.sleep(3)

driver.find_element(By.LINK_TEXT, "Context Menu").click()
time.sleep(3)