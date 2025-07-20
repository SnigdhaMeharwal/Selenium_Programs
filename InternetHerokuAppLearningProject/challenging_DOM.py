import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/")
time.sleep(3)

driver.find_element(By.LINK_TEXT, "Challenging DOM").click()
time.sleep(3)

print(f"Page Title: {driver.title}")

# button_classes = ['button', 'button alert', 'button success']
# for button_class in button_classes:
#     button = driver.find_element(By.CLASS_NAME, button_class)
#     button.click()
#     time.sleep(3)

button = driver.find_element(By.CLASS_NAME, "button")
button.click()
time.sleep(3)

print("Extracting data from the table displayed: ")
headers = driver.find_elements(By.XPATH, "//table/thead/tr")
header_text = [header.text for header in headers]
print(f"Header text: {header_text}")

rows = driver.find_elements(By.XPATH, "//table/tbody/tr")
for row in rows:
    cells = row.find_elements(By.TAG_NAME, "td")
    row_data = [cell.text for cell in cells]
    print(row_data)


print("Interacting with edit and delete links in the table:")
first_row_link = rows[0].find_element(By.LINK_TEXT,"edit")
print("Clicking 'edit' link")
time.sleep(3)
first_row_link.click()
time.sleep(3)
driver.back()

first_row_link = rows[0].find_element(By.LINK_TEXT,"delete")
print("Clicking 'delete' link")
time.sleep(3)
first_row_link.click()
time.sleep(3)
driver.back()

driver.quit()




