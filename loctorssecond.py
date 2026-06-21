import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

#chrome driver service

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/client/#/auth/login")

driver.find_element(By.PARTIAL_LINK_TEXT, "Forgot").click()
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("demo@gmail.com")

driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("Hello@1234")
driver.find_element(By.CSS_SELECTOR, "#confirmPassword").send_keys("Hello@1234")
driver.find_element(By.XPATH, "//button[@type='submit']").click()

#static drop downs
#dropdown = Select(driver.find_element())
#dropdown.






#xpath   -  //tagname[@Atribute=value]
#css -  tagname[attribute='value']
















time.sleep(2)