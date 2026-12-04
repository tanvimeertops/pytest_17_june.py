from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# open new browser
driver=webdriver.Chrome()
#open website
driver.get("https://www.saucedemo.com/")
time.sleep(1)
driver.find_element(By.ID,"user-name").send_keys("standard_user")
time.sleep(1)
driver.find_element(By.ID,"password").send_keys("secret_sauce")
time.sleep(1)
driver.find_element(By.NAME,"login-button").click()
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,"#react-burger-menu-btn").click()
time.sleep(1)
driver.find_element(By.XPATH,'//*[@id="inventory_sidebar_link"]').click()
time.sleep(3)
driver.find_element(By.XPATH,'//*[@id="dynamic_catalog_sidebar_link"]').click()
time.sleep(3)   
driver.close()



