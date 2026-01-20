"""
Checkout Overview Page Object for saucedemo.com
Contains all locators and methods related to the checkout overview page.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutOverviewPage(BasePage):
    """
    Page Object for the Checkout Overview Page.
    Implements method chaining for fluent test writing.
    """

    # Locators for checkout overview page elements
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")
    PAYMENT_INFO = (By.CSS_SELECTOR, "div[data-test='payment-info-value']")
    SHIPPING_INFO = (By.CSS_SELECTOR, "div[data-test='shipping-info-value']")

    def __init__(self, driver):
        """
        Initialize Checkout Overview Page.
        
        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def get_cart_item_names(self):
        """
        Get list of all product names in the checkout overview.
        
        Returns:
            list: List of product name strings
        """
        item_elements = self.find_elements(self.CART_ITEM_NAMES)
        return [element.text for element in item_elements]

    def get_cart_item_prices(self):
        """
        Get list of all product prices in the checkout overview.
        
        Returns:
            list: List of product prices as strings
        """
        price_elements = self.find_elements(self.CART_ITEM_PRICES)
        return [element.text for element in price_elements]

    def get_subtotal(self):
        """
        Get the subtotal amount.
        
        Returns:
            str: Subtotal text (e.g., "Item total: $29.99")
        """
        return self.get_text(self.SUBTOTAL)

    def get_tax(self):
        """
        Get the tax amount.
        
        Returns:
            str: Tax text (e.g., "Tax: $2.40")
        """
        return self.get_text(self.TAX)

    def get_total(self):
        """
        Get the total amount.
        
        Returns:
            str: Total text (e.g., "Total: $32.39")
        """
        return self.get_text(self.TOTAL)

    def get_payment_info(self):
        """
        Get the payment information.
        
        Returns:
            str: Payment info text
        """
        return self.get_text(self.PAYMENT_INFO)

    def get_shipping_info(self):
        """
        Get the shipping information.
        
        Returns:
            str: Shipping info text
        """
        return self.get_text(self.SHIPPING_INFO)

    def click_finish(self):
        """
        Click 'Finish' button to complete the order.
        
        Returns:
            CheckoutCompletePage: Instance of checkout complete page
        """
        self.click(self.FINISH_BUTTON)
        from pages.checkout_complete_page import CheckoutCompletePage
        return CheckoutCompletePage(self.driver)

    def click_cancel(self):
        """
        Click 'Cancel' button to go back to product listing.
        
        Returns:
            ProductListingPage: Instance of product listing page
        """
        self.click(self.CANCEL_BUTTON)
        from pages.product_listing_page import ProductListingPage
        return ProductListingPage(self.driver)

    def verify_product_in_overview(self, product_name):
        """
        Verify if a specific product is in the checkout overview.
        
        Args:
            product_name: Name of the product to verify
            
        Returns:
            bool: True if product is in overview, False otherwise
        """
        overview_items = self.get_cart_item_names()
        return product_name in overview_items

    def get_item_count(self):
        """
        Get the number of items in the checkout overview.
        
        Returns:
            int: Number of items
        """
        items = self.find_elements(self.CART_ITEMS)
        return len(items)