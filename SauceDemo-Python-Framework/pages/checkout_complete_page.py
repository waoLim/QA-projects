"""
Checkout Complete Page Object for saucedemo.com
Contains all locators and methods related to the order confirmation page.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    """
    Page Object for the Checkout Complete Page.
    Implements method chaining for fluent test writing.
    """

    # Locators for checkout complete page elements
    SUCCESS_HEADER = (By.CLASS_NAME, "complete-header")
    SUCCESS_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")
    PONY_EXPRESS_IMAGE = (By.CLASS_NAME, "pony_express")

    def __init__(self, driver):
        """
        Initialize Checkout Complete Page.
        
        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def get_success_header(self):
        """
        Get the success header text.
        
        Returns:
            str: Success header text (e.g., "Thank you for your order!")
        """
        return self.get_text(self.SUCCESS_HEADER)

    def get_success_message(self):
        """
        Get the success message text.
        
        Returns:
            str: Success message text
        """
        return self.get_text(self.SUCCESS_TEXT)

    def verify_success_message(self):
        """
        Verify that the success message is displayed.
        This is a common assertion helper method.
        
        Returns:
            bool: True if success message is displayed, False otherwise
        """
        return self.is_displayed(self.SUCCESS_HEADER)

    def is_order_complete(self):
        """
        Check if order completion page is displayed.
        
        Returns:
            bool: True if on order complete page, False otherwise
        """
        return self.is_displayed(self.SUCCESS_HEADER) and self.is_displayed(self.PONY_EXPRESS_IMAGE)

    def click_back_home(self):
        """
        Click 'Back Home' button to return to product listing.
        
        Returns:
            ProductListingPage: Instance of product listing page
        """
        self.click(self.BACK_HOME_BUTTON)
        from pages.product_listing_page import ProductListingPage
        return ProductListingPage(self.driver)

    def verify_order_success(self, expected_header="Thank you for your order!"):
        """
        Verify order success with expected header text.
        
        Args:
            expected_header: Expected success header text
            
        Returns:
            bool: True if header matches expected text, False otherwise
        """
        actual_header = self.get_success_header()
        return actual_header == expected_header