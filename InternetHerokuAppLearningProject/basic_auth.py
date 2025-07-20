import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver= webdriver.Chrome()
# driver.get("https://the-internet.herokuapp.com/basic_auth")
# time.sleep(3)

username="admin"
password="admin"

url=f"https://{username}:{password}@the-internet.herokuapp.com/basic_auth"
driver.get(url)
time.sleep(3)

print("Page Title: ", driver.title)

header= driver.find_element(By.TAG_NAME,"h3")
print("Page Heading is: ", header.text)

assert "Congratulations!" in driver.page_source

pageContent= driver.find_element(By.TAG_NAME,"p")
print("Page Content is: ", pageContent.text)

driver.close()
driver.quit()