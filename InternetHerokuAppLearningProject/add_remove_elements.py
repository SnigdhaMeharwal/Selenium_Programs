import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver= webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/add_remove_elements/")
time.sleep(3)

print("Page Title: ", driver.title)

header= driver.find_element(By.TAG_NAME,"h3")
print("Page Heading is: ", header.text)

# click add button
addButton_number=int(input("Enter the number of the 'Delete' button you want to add: "))
addButton = driver.find_element(By.XPATH, "//button[text()='Add Element']")
for i in range(addButton_number):
    addButton.click()
    time.sleep(1)

print(f"Delete button has been added {addButton_number} times.")

deleteButton_number=int(input("Enter the number of the 'Delete' button you want to delete: "))
deleteButton = driver.find_elements(By.CLASS_NAME, "added-manually")
for i in range(deleteButton_number):
    deleteButton[i].click()
    time.sleep(1)

print(f"Delete button has been deleted {deleteButton_number} times.")
time.sleep(3)
remainingDeleteButtons=driver.find_elements(By.CLASS_NAME, "added-manually")
print(f"The number of remaining deleted buttons is: {len(remainingDeleteButtons)}")

driver.quit()