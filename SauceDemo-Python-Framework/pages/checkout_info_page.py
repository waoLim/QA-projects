"""
Checkout Your Information Page Object for saucedemo.com
Contains all locators and methods related to the checkout information page.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutYourInformationPage(BasePage):
    """
    Page Object for the Checkout Your Information Page.
    Implements method chaining for fluent test writing.
    """

    # Locators for checkout information page elements
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def __init__(self, driver):
        """
        Initialize Checkout Your Information Page.
        
        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def enter_first_name(self, first_name):
        """
        Enter first name in the checkout form.
        
        Args:
            first_name: First name string
            
        Returns:
            self: CheckoutYourInformationPage instance for method chaining
        """
        self.send_keys(self.FIRST_NAME_INPUT, first_name)
        return self

    def enter_last_name(self, last_name):
        """
        Enter last name in the checkout form.
        
        Args:
            last_name: Last name string
            
        Returns:
            self: CheckoutYourInformationPage instance for method chaining
        """
        self.send_keys(self.LAST_NAME_INPUT, last_name)
        return self

    def enter_postal_code(self, postal_code):
        """
        Enter postal code in the checkout form.
        
        Args:
            postal_code: Postal code string
            
        Returns:
            self: CheckoutYourInformationPage instance for method chaining
        """
        self.send_keys(self.POSTAL_CODE_INPUT, postal_code)
        return self

    def click_continue(self):
        """
        Click 'Continue' button to proceed to checkout overview.
        
        Returns:
            CheckoutOverviewPage: Instance of checkout overview page
        """
        self.click(self.CONTINUE_BUTTON)
        from pages.checkout_overview_page import CheckoutOverviewPage
        return CheckoutOverviewPage(self.driver)

    def click_cancel(self):
        """
        Click 'Cancel' button to go back to cart.
        
        Returns:
            CartPage: Instance of cart page
        """
        self.click(self.CANCEL_BUTTON)
        from pages.cart_page import CartPage
        return CartPage(self.driver)

    def fill_checkout_info(self, first_name, last_name, postal_code):
        """
        Fill all checkout information fields and continue.
        This is a convenience method that combines all steps.
        
        Args:
            first_name: First name string
            last_name: Last name string
            postal_code: Postal code string
            
        Returns:
            CheckoutOverviewPage: Instance of checkout overview page
        """
        return (self.enter_first_name(first_name)
                   .enter_last_name(last_name)
                   .enter_postal_code(postal_code)
                   .click_continue())

    def get_error_message(self):
        """
        Get the error message text if validation fails.
        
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