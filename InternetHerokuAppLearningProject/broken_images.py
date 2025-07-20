import time

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/")
time.sleep(3)

driver.find_element(By.LINK_TEXT, "Broken Images").click()
time.sleep(3)

print(f"Page Title: {driver.title}")

images = driver.find_elements(By.TAG_NAME, "img")
print(f"Number of images: {len(images)}")

broken_images = 0
for image in images:
    image_url = image.get_attribute("src")
    response = requests.get(image_url)
    if response.status_code != 200:
        broken_images += 1
        print(f"Broken image: {image_url} and Response: {response.status_code}")
    else:
        print(f"Valid image: {image_url}")

print (f"Number of broken images: {broken_images}")
driver.quit()