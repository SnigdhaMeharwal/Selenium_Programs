import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get("https://edwheel.com/index.php/selenium-practice/")
driver.maximize_window()

print("Title of the application is : ", driver.title)

# input textbox
driver.find_element(By.ID, 'name').send_keys("TestName")
driver.find_element(By.ID, 'email').send_keys("testemail@gmail.com")

# dropdown
dropdwon = driver.find_element(By.ID, 'dropdown')
selected_values =Select(dropdwon)
time.sleep(3)
selected_values.select_by_visible_text("DPValue 1")
time.sleep(3)
selected_values.select_by_index(1)
time.sleep(3)
selected_values.select_by_value("DPValue3")
time.sleep(3)

# checkbox
driver.find_element(By.ID, 'chbValue1').click()
time.sleep(3)

# button
driver.find_element(By.ID, 'resetButton').click()
time.sleep(3)

# listbox
listbox = driver.find_element(By.ID, 'listbox')
Select(listbox).select_by_visible_text("List 2")
time.sleep(3)
Select(listbox).select_by_value("list1")
time.sleep(3)
Select(listbox).select_by_index(2)
time.sleep(3)

# radio button
driver.find_element(By.ID, 'radio1').click()
time.sleep(3)

# link
driver.find_element(By.PARTIAL_LINK_TEXT, 'Sample').click()
time.sleep(3)

# auto-suggestion
driver.find_element(By.ID, 'countrySuggestion').send_keys("Australia")







