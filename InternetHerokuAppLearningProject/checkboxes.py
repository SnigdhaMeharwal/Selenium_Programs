import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/")
time.sleep(3)

driver.find_element(By.LINK_TEXT, "Checkboxes").click()
time.sleep(3)

checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox']")

for index, checkbox in enumerate(checkboxes):
    if not checkbox.is_selected():
        print(f"Checkbox {index+1} is not selected")
        checkbox.click()
        print(f"Checkbox {index+1} is clicked")
        time.sleep(3)
    else:
        print(f"Checkbox {index+1} is already selected")

for index, checkbox in enumerate(checkboxes):
    status = "selected" if checkbox.is_selected() else "not selected"
    print(f"Checkbox {index+1} is {status}")

time.sleep(3)
driver.quit()
