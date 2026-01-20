"""
Cart Page Object for saucedemo.com
Contains all locators and methods related to the shopping cart page.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """
    Page Object for the Shopping Cart Page.
    Implements method chaining for fluent test writing.
    """

    # Locators for cart page elements
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_QUANTITY = (By.CLASS_NAME, "cart_quantity")

    def __init__(self, driver):
        """
        Initialize Cart Page.
        
        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def get_cart_item_names(self):
        """
        Get list of all product names in the cart.
        
        Returns:
            list: List of product name strings
        """
        item_elements = self.find_elements(self.CART_ITEM_NAMES)
        return [element.text for element in item_elements]

    def get_cart_item_prices(self):
        """
        Get list of all product prices in the cart.
        
        Returns:
            list: List of product prices as strings
        """
        price_elements = self.find_elements(self.CART_ITEM_PRICES)
        return [element.text for element in price_elements]

    def get_cart_item_count(self):
        """
        Get the number of items in the cart.
        
        Returns:
            int: Number of items in cart
        """
        items = self.find_elements(self.CART_ITEMS)
        return len(items)

    def remove_item(self, product_name):
        """
        Remove a specific product from the cart by product name.
        
        Args:
            product_name: Name of the product to remove
            
        Returns:
            self: CartPage instance for method chaining
        """
        # Create dynamic locator based on product name
        button_id = product_name.lower().replace(" ", "-")
        remove_button = (By.ID, f"remove-{button_id}")
        self.click(remove_button)
        return self

    def click_continue_shopping(self):
        """
        Click 'Continue Shopping' button to return to product listing.
        
        Returns:
            ProductListingPage: Instance of product listing page
        """
        self.click(self.CONTINUE_SHOPPING_BUTTON)
        from pages.product_listing_page import ProductListingPage
        return ProductListingPage(self.driver)

    def click_checkout(self):
        """
        Click 'Checkout' button to proceed to checkout.
        
        Returns:
            CheckoutYourInformationPage: Instance of checkout information page
        """
        self.click(self.CHECKOUT_BUTTON)
        from pages.checkout_info_page import CheckoutYourInformationPage
        return CheckoutYourInformationPage(self.driver)

    def is_cart_empty(self):
        """
        Check if the cart is empty.
        
        Returns:
            bool: True if cart is empty, False otherwise
        """
        try:
            items = self.find_elements(self.CART_ITEMS)
            return len(items) == 0
        except:
            return True

    def verify_product_in_cart(self, product_name):
        """
        Verify if a specific product is in the cart.
        
        Args:
            product_name: Name of the product to verify
            
        Returns:
            bool: True if product is in cart, False otherwise
        """
        cart_items = self.get_cart_item_names()
        return product_name in cart_items