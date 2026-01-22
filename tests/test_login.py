import logging
from selenium.webdriver.common.by import By


def test_valid_login(driver):
    logging.info("Test valid login started")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert "inventory" in driver.current_url
    logging.info("Valid login passed")


def test_invalid_login(driver):
    logging.info("Test invalid login started")

    driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("wrong_pass")
    driver.find_element(By.ID, "login-button").click()

    error = driver.find_element(By.CLASS_NAME, "error-message-container").text
    assert "Username and password do not match" in error


def test_add_to_cart(driver):
    logging.info("Test add to cart started")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    item = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert "Backpack" in item
