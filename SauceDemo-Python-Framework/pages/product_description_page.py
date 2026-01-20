"""
Product Description Page Object for saucedemo.com
Contains all locators and methods related to individual product detail pages.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductDescriptionPage(BasePage):
    """
    Page Object for the Product Description Page.
    Implements method chaining for fluent test writing.
    """

    # Locators for product description page elements
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_details_name")
    PRODUCT_DESCRIPTION = (By.CLASS_NAME, "inventory_details_desc")
    PRODUCT_PRICE = (By.CLASS_NAME, "inventory_details_price")
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button[id^='add-to-cart']")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "button[id^='remove']")
    BACK_TO_PRODUCTS_BUTTON = (By.ID, "back-to-products")
    PRODUCT_IMAGE = (By.CLASS_NAME, "inventory_details_img")

    def __init__(self, driver):
        """
        Initialize Product Description Page.
        
        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def get_product_name(self):
        """
        Get the name of the product.
        
        Returns:
            str: Product name
        """
        return self.get_text(self.PRODUCT_NAME)

    def get_product_description(self):
        """
        Get the description of the product.
        
        Returns:
            str: Product description text
        """
        return self.get_text(self.PRODUCT_DESCRIPTION)

    def get_product_price(self):
        """
        Get the price of the product.
        
        Returns:
            str: Product price (with $ symbol)
        """
        return self.get_text(self.PRODUCT_PRICE)

    def click_add_to_cart(self):
        """
        Click the 'Add to cart' button.
        
        Returns:
            self: ProductDescriptionPage instance for method chaining
        """
        self.click(self.ADD_TO_CART_BUTTON)
        return self

    def click_remove(self):
        """
        Click the 'Remove' button to remove item from cart.
        
        Returns:
            self: ProductDescriptionPage instance for method chaining
        """
        self.click(self.REMOVE_BUTTON)
        return self

    def click_back_to_products(self):
        """
        Click the 'Back to products' button to return to product listing.
        
        Returns:
            ProductListingPage: Instance of product listing page
        """
        self.click(self.BACK_TO_PRODUCTS_BUTTON)
        from pages.product_listing_page import ProductListingPage
        return ProductListingPage(self.driver)

    def is_add_to_cart_displayed(self):
        """
        Check if 'Add to cart' button is displayed.
        
        Returns:
            bool: True if button is displayed, False otherwise
        """
        return self.is_displayed(self.ADD_TO_CART_BUTTON)

    def is_remove_displayed(self):
        """
        Check if 'Remove' button is displayed.
        
        Returns:
            bool: True if button is displayed, False otherwise
        """
        return self.is_displayed(self.REMOVE_BUTTON)