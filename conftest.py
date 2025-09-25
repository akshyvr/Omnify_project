import time
from selenium import webdriver
from test_data_file import TestData, Test_locatores
import pytest


t = TestData()
l = Test_locatores()

@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.get(t.BASE_URL)
    yield driver
    driver.quit()


@pytest.fixture
def login(setup):
    driver = setup
    time.sleep(2)
    driver.maximize_window()
    # Example: Enter invalid credentials
    driver.find_element(*l.LOGIN_USERNAME).send_keys(t.VALID_USERNAME)
    driver.find_element(*l.LOGIN_PASSWORD).send_keys(t.VALID_PASSWORD)
    driver.find_element(*l.LOGIN_BTN).click()
    time.sleep(2)

    return driver

