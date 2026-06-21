from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support import wait, expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()

driver.implicitly_wait(4)
driver.get("https://rahulshettyacademy.com/angularpractice/")

driver.find_element(By.CSS_SELECTOR, "a[href*='shop']").click()

products = driver.find_elements(By.CSS_SELECTOR, "div[class='card h-100']")
for product in products:
    productName = product.find_element(By.CSS_SELECTOR,"div h4 a").text
    if productName == "Blackberry":
        product.find_element(By.CSS_SELECTOR, "div button").click()


driver.find_element(By.CSS_SELECTOR, "a[class='nav-link btn btn-primary']").click()
driver.find_element(By.CSS_SELECTOR, "button[class='btn btn-success']").click()
driver.find_element(By.CSS_SELECTOR, "input[class*='filter-input form-control']").send_keys('ind')
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT,"India")))
driver.find_element(By.LINK_TEXT,"India").click()
driver.find_element(By.XPATH, "//div[@class='checkbox checkbox-primary']").click()
driver.find_element(By.CSS_SELECTOR, "input[class='btn btn-success btn-lg']").click()

sucText = driver.find_element(By.CSS_SELECTOR, "div[class*='alert-success']").text

assert "Success! Thank you!" in sucText

driver.close()


