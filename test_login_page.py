import time
import pytest
from test_data_file import TestData, Test_locatores
import logging
from selenium.webdriver.common.by import By

t = TestData()
l = Test_locatores()
class TestLoginPage:

    @pytest.mark.sanity
    def test_url(self,setup):
        driver = setup
        time.sleep(2)
        assert driver.title == t.expected_title, f"Expected '{t.expected_title}', got '{driver.title}'"

    @pytest.mark.regression
    def test_login_with_invalid_input(self,setup):
        driver = setup
        time.sleep(2)
        driver.maximize_window()
        # Example: Enter invalid credentials
        driver.find_element(*l.LOGIN_USERNAME).send_keys(t.INVALID_USERNAME)
        driver.find_element(*l.LOGIN_PASSWORD).send_keys(t.INVALID_PASSWORD)
        driver.find_element(*l.LOGIN_BTN).click()
        time.sleep(2)
        error_message = driver.find_element(*l.LOGIN_ERROR).text
        assert t.EXPECTED_LOGIN_ERROR in error_message

    @pytest.mark.sanity
    def test_login_with_valid_input(self,setup):
        driver = setup
        time.sleep(3)
        driver.maximize_window()
        # Example: Enter invalid credentials
        driver.find_element(*l.LOGIN_USERNAME).send_keys(t.VALID_USERNAME)
        driver.find_element(*l.LOGIN_PASSWORD).send_keys(t.VALID_PASSWORD)
        driver.find_element(*l.LOGIN_BTN).click()
        time.sleep(3)
        menu = driver.find_elements(*l.HOME_MODULES)
        menu_texts = [item.text for item in menu]
        assert t.PIM_MODULE in menu_texts

    @pytest.mark.regression
    def test_login_with_empty_credentials(self,setup):
        driver = setup
        time.sleep(2)
        driver.maximize_window()
        driver.find_element(*l.LOGIN_BTN).click()
        assert driver.find_element(*l.REQUIRED_ERROR).is_displayed()










