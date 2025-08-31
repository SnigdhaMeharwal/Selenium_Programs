from selenium import webdriver

webdriver.Chrome()
driver = webdriver.Chrome()
driver.get("https://edwheel.com/index.php/selenium-practice/")
driver.maximize_window()

print("Title of the application is : ", driver.title)


driver.quit()