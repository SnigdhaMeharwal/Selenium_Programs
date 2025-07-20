import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver= webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/abtest")
time.sleep(3)

print("Page Title: ", driver.title)

header= driver.find_element(By.TAG_NAME,"h3")
print("Page Heading is: ", header.text)

description= driver.find_element(By.TAG_NAME,"p")
print("Page Description is: ", description.text)

# footer= driver.find_element(By.TAG_NAME,"a") --???? print footer text

driver.quit()







