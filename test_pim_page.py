
import time
import pytest
import random
from test_data_file import TestData,  Test_locatores
from selenium.webdriver.common.by import By

t = TestData()
l = Test_locatores()

class TestPIMMODULE:
    @pytest.mark.regression
    def test_pim_page_landing(self,login):
        driver = login
        menu = driver.find_elements(*l.HOME_MODULES)
        menu_texts = [item.text for item in menu]
        assert t.PIM_MODULE in menu_texts
        next(item.click() for item in menu if item.text.strip() == t.PIM_MODULE)

    @pytest.mark.regression
    def test_create_employee_data(self,login):
        driver = login
        menu = driver.find_elements(*l.HOME_MODULES)
        menu_texts = [item.text for item in menu]
        assert t.PIM_MODULE in menu_texts
        next(item.click() for item in menu if item.text.strip() == t.PIM_MODULE)
        time.sleep(2)
        driver.find_element(*l.ADD_EMPLOYEE_BTN).click()
        time.sleep(2)
        # Fill in employee details (example)
        for i in range(4):
            time.sleep(2)
            driver.find_element(*l.FNAME).send_keys(t.FNAME[i])
            driver.find_element(*l.LNAME).send_keys(random.choice(t.LNAME))
            driver.find_element(*l.E_ID).clear()
            driver.find_element(*l.E_ID).send_keys(random.randint(500, 800))
            driver.find_element(*l.E_DATA_SAVE_BUTTON).click()
            time.sleep(1)
            driver.find_element(*l.EMP_LIST_BTN).click()
            time.sleep(1)
            emplyee_data = driver.find_element(*l.EMP_DATA).text
            assert t.FNAME[i] in emplyee_data
            driver.find_element(*l.ADD_EMPLOYEE_BTN).click()
        time.sleep(2)
        driver.find_element(*l.DASHBOARD).click()
        driver.find_element(*l.USER_PROFILE).click()
        driver.find_element(*l.LOGOUT).click()

    @pytest.mark.sanity
    def test_success_msg(self,login):
        driver = login
        menu = driver.find_elements(*l.HOME_MODULES)
        next(item.click() for item in menu if item.text.strip() == t.PIM_MODULE)
        time.sleep(3)
        driver.find_element(*l.ADD_EMPLOYEE_BTN).click()
        time.sleep(2)
        driver.find_element(*l.FNAME).send_keys(random.choice(t.FNAME))
        driver.find_element(*l.LNAME).send_keys(random.choice(t.LNAME))
        driver.find_element(*l.E_ID).clear()
        time.sleep(2)
        driver.find_element(*l.E_ID).send_keys(random.randint(500, 800))
        driver.find_element(*l.E_DATA_SAVE_BUTTON).click()
        time.sleep(2)
        actual_msg = driver.find_element(*l.SUCCESS_DAILOG).text
        assert t.success_msg in actual_msg, "Success message not displayed"










