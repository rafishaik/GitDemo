from selenium.webdriver.common.by import By
from pageObjects.checkout_confermation import Checkout_Confermation


class ShopPage:
    def __init__(self,driver):
        self.driver = driver
        self.shop_link = (By.CSS_SELECTOR, "a[href*='shop']")
        self.product_cards = (By.CSS_SELECTOR, "div[class='card h-100']")
        self.checkout_button = (By.CSS_SELECTOR, "a[class='nav-link btn btn-primary']")




    def add_product_to_cart(self,product_name):
        self.driver.find_element(*self.shop_link).click()
        products = self.driver.find_elements(*self.product_cards)
        for product in products:
            productName = product.find_element(By.CSS_SELECTOR, "div h4 a").text
            if productName == product_name:
                product.find_element(By.CSS_SELECTOR, "div button").click()

    def goToCart(self):
        self.driver.find_element(*self.checkout_button).click()
        checkout_confirmation = Checkout_Confermation(self.driver)
        return checkout_confirmation






