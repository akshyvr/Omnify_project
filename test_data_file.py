from selenium.webdriver.common.by import By
class Test_locatores:
    from selenium.webdriver.common.by import By

    by_name = By.NAME  # internally just 'name'
    by_xpath = By.XPATH
    uname = "username"
    passwd = "password"
    err = "//p[normalize-space()='Invalid credentials']"
    required_err = "//span[normalize-space()='Required']"
    login_btn = "//button[@type='submit']"
    LOGIN_USERNAME = (by_name, uname)
    LOGIN_PASSWORD = (by_name, passwd)
    LOGIN_BTN = (by_xpath, login_btn)
    LOGIN_ERROR = (by_xpath, err)
    REQUIRED_ERROR = (by_xpath, required_err)


    modules = "//ul[@class='oxd-main-menu']//li"
    fname = "firstName"
    lname = "lastName"
    e_id = "(//input[@class='oxd-input oxd-input--active'])[2]"
    add_employee_btn =  "(//a[@href='#'])[2]"
    e_data_save_btn =  "//button[@class='oxd-button oxd-button--medium oxd-button--secondary orangehrm-left-space']"
    emp_list_btn = "//li[normalize-space()='Employee List']"
    emp_database = "//div[@class='oxd-table-body']"
    dashboard_module = "(//a[@class='oxd-main-menu-item'])[7]"
    profile_pic  = "//p[@class='oxd-userdropdown-name']"
    logout_btn = "//a[normalize-space()='Logout']"
    sucess_dailog = "//div[contains(@class, 'oxd-toast--success')]"
    HOME_MODULES = (by_xpath, modules)
    FNAME = (by_name, fname)
    LNAME = (by_name, lname)
    E_ID = (by_xpath, e_id)
    E_DATA_SAVE_BUTTON = (by_xpath, e_data_save_btn)
    ADD_EMPLOYEE_BTN = (by_xpath, add_employee_btn)
    EMP_LIST_BTN = (by_xpath, emp_list_btn)
    EMP_DATA = (by_xpath, emp_database)
    DASHBOARD = (by_xpath, dashboard_module)
    USER_PROFILE = (by_xpath, profile_pic)
    LOGOUT = (by_xpath, logout_btn)
    SUCCESS_DAILOG = (by_xpath, sucess_dailog)
class TestData:
    # URL
    BASE_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    #tittle
    expected_title = "OrangeHRM"

    # Valid credentials
    VALID_USERNAME = "Admin"
    VALID_PASSWORD = "admin123"

    # Invalid credentials
    INVALID_USERNAME = "Admin123"
    INVALID_PASSWORD = "WrongPass"

    #expected login error messages
    EXPECTED_LOGIN_ERROR = "Invalid credentials"

    PIM_MODULE = "PIM"

    # Employee data
    FNAME = ["Davis", "Alice", "Brown", "Bans", "David", "Russel", "Clark", "Emma"]
    LNAME = ["Smith", "Johnson", "Jown", "Lee", "Walker", "Ross", "Clark", "Martin"]

    # Roles or dropdown values
    success_msg = "Success"


