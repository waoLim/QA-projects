"""
Login Page Object for saucedemo.com
Contains all locators and methods related to the login page.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """
    Page Object for the Login Page.
    Implements method chaining for fluent test writing.
    """

    # Locators for login page elements
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")
    ERROR_BUTTON = (By.CLASS_NAME, "error-button")

    def __init__(self, driver):
        """
        Initialize Login Page.
        
        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def enter_username(self, username):
        """
        Enter username into the username field.
        
        Args:
            username: Username string to enter
            
        Returns:
            self: LoginPage instance for method chaining
        """
        self.send_keys(self.USERNAME_INPUT, username)
        return self

    def enter_password(self, password):
        """
        Enter password into the password field.
        
        Args:
            password: Password string to enter
            
        Returns:
            self: LoginPage instance for method chaining
        """
        self.send_keys(self.PASSWORD_INPUT, password)
        return self

    def click_login(self):
        """
        Click the login button.
        
        Returns:
            ProductListingPage: Instance of product listing page after successful login
        """
        self.click(self.LOGIN_BUTTON)
        from pages.product_listing_page import ProductListingPage
        return ProductListingPage(self.driver)

    def get_error_message(self):
        """
        Get the error message text displayed on failed login.
        
        Returns:
            str: Error message text
        """
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self):
        """
        Check if error message is displayed.
        
        Returns:
            bool: True if error is displayed, False otherwise
        """
        return self.is_displayed(self.ERROR_MESSAGE)

    def login(self, username, password):
        """
        Complete login action - enter credentials and click login.
        This is a convenience method that combines all login steps.
        
        Args:
            username: Username string
            password: Password string
            
        Returns:
            ProductListingPage: Instance of product listing page after successful login
        """
        return self.enter_username(username).enter_password(password).click_login()