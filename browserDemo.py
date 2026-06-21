import time

from selenium import webdriver
from selenium.webdriver.common.by import By

#chrome driver service

driver = webdriver.Edge()
driver.get("https://sso.teachable.com/secure/9521/identity/sign_up/otp?wizard_id=E6Ws8DQZbPkMaiD_85fiB3jSJr6lzDeIkGHR7vzhEHbjRIsa7rJLD4w3LpU9KmSni4PIqQ0YhDn5c-cts4qp3g")




#xpath   -  //tagname[@Atribute=value]
#css -  tagname[attribute='value']


driver.find_element(By.ID, "email").send_keys("hi@gmail.com")
driver.find_element(By.XPATH, "//input[@id='name']").send_keys("rafi")
driver.find_element(By.NAME, "allowMarketingEmails").click()















time.sleep(2)