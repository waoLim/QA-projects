"""
Test suite for login functionality.
Contains tests for successful login, failed login scenarios, and data-driven tests.
"""

import pytest
from pages.login_page import LoginPage
from utils.data_reader import DataReader


class TestLogin:
    """
    Test class for login functionality.
    Groups all login-related tests together.
    """

    def test_successful_login(self, driver):
        """
        Test successful login with valid credentials.
        
        Steps:
        1. Navigate to login page
        2. Enter valid username and password
        3. Click login button
        4. Verify user is redirected to products page
        """
        # Arrange: Get valid user credentials
        valid_user = DataReader.get_valid_user()
        login_page = LoginPage(driver)
        
        # Act: Perform login using method chaining
        product_page = (login_page
                       .enter_username(valid_user["username"])
                       .enter_password(valid_user["password"])
                       .click_login())
        
        # Assert: Verify successful login by checking if product page is displayed
        assert product_page.is_product_page_displayed(), \
            "Login failed: Product page is not displayed after login"

    def test_successful_login_shorthand(self, driver):
        """
        Test successful login using the convenience login() method.
        Demonstrates alternative approach to the method chaining pattern.
        """
        # Arrange
        valid_user = DataReader.get_valid_user()
        login_page = LoginPage(driver)
        
        # Act: Use the shorthand login method
        product_page = login_page.login(valid_user["username"], valid_user["password"])
        
        # Assert
        assert product_page.is_product_page_displayed(), \
            "Login failed: Product page is not displayed"

    @pytest.mark.parametrize("user_data", DataReader.get_invalid_users())
    def test_login_with_invalid_credentials(self, driver, user_data):
        """
        Data-driven test for login with invalid credentials.
        Tests multiple invalid credential scenarios using parametrize.
        
        Args:
            driver: WebDriver fixture
            user_data: Dictionary containing username, password, and expected error
        """
        # Arrange
        login_page = LoginPage(driver)
        
        # Act: Attempt login with invalid credentials
        login_page.enter_username(user_data["username"]) \
                  .enter_password(user_data["password"]) \
                  .click_login()
        
        # Assert: Verify error message is displayed
        assert login_page.is_error_displayed(), \
            f"Error message not displayed for credentials: {user_data['username']}"
        
        # Assert: Verify correct error message
        actual_error = login_page.get_error_message()
        assert user_data["expected_error"] in actual_error, \
            f"Expected error: '{user_data['expected_error']}', but got: '{actual_error}'"

    def test_login_with_locked_user(self, driver):
        """
        Test login attempt with a locked out user account.
        
        Expected behavior: User should see an error message about locked account
        """
        # Arrange
        users = DataReader.get_test_users()
        locked_user = users["locked_user"]
        login_page = LoginPage(driver)
        
        # Act
        login_page.enter_username(locked_user["username"]) \
                  .enter_password(locked_user["password"]) \
                  .click_login()
        
        # Assert
        assert login_page.is_error_displayed(), \
            "Error message not displayed for locked user"
        
        error_message = login_page.get_error_message()
        assert "locked out" in error_message.lower(), \
            f"Expected 'locked out' in error message, but got: '{error_message}'"

    def test_login_empty_credentials(self, driver):
        """
        Test login with empty username and password fields.
        
        Expected behavior: Error message should indicate username is required
        """
        # Arrange
        login_page = LoginPage(driver)
        
        # Act: Click login without entering credentials
        login_page.click_login()
        
        # Assert
        assert login_page.is_error_displayed(), \
            "Error message not displayed for empty credentials"
        
        error_message = login_page.get_error_message()
        assert "Username is required" in error_message, \
            f"Expected 'Username is required' in error, but got: '{error_message}'"

    def test_login_and_logout(self, driver):
        """
        Test complete login and logout flow.
        
        Steps:
        1. Login with valid credentials
        2. Verify successful login
        3. Logout
        4. Verify redirected back to login page
        """
        # Arrange
        valid_user = DataReader.get_valid_user()
        login_page = LoginPage(driver)
        
        # Act: Login
        product_page = login_page.login(valid_user["username"], valid_user["password"])
        
        # Assert: Verify login successful
        assert product_page.is_product_page_displayed(), \
            "Login failed"
        
        # Act: Logout
        returned_login_page = product_page.logout()
        
        # Assert: Verify we're back on login page
        # We check by verifying login button is displayed
        assert returned_login_page.is_displayed(returned_login_page.LOGIN_BUTTON), \
            "Logout failed: Not redirected to login page"