"""
Product Listing Page Object for saucedemo.com
Contains all locators and methods related to the products page.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class ProductListingPage(BasePage):
    """
    Page Object for the Product Listing Page.
    Implements method chaining for fluent test writing.
    """

    # Locators for product listing page elements
    PRODUCT_SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    INVENTORY_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    INVENTORY_ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        """
        Initialize Product Listing Page.
        
        Args:
            driver: Selenium WebDriver instance
        """
        super().__init__(driver)

    def add_product_to_cart(self, product_name):
        """
        Add a specific product to cart by product name.
        
        Args:
            product_name: Name of the product to add
            
        Returns:
            self: ProductListingPage instance for method chaining
        """
        # Create dynamic locator based on product name
        # Convert product name to the button ID format used by the site
        button_id = product_name.lower().replace(" ", "-")
        add_button = (By.ID, f"add-to-cart-{button_id}")
        self.click(add_button)
        return self

    def remove_product_from_cart(self, product_name):
        """
        Remove a specific product from cart by product name.
        
        Args:
            product_name: Name of the product to remove
            
        Returns:
            self: ProductListingPage instance for method chaining
        """
        # Create dynamic locator for remove button
        button_id = product_name.lower().replace(" ", "-")
        remove_button = (By.ID, f"remove-{button_id}")
        self.click(remove_button)
        return self

    def click_product(self, product_name):
        """
        Click on a product name to view its details.
        
        Args:
            product_name: Name of the product to click
            
        Returns:
            ProductDescriptionPage: Instance of product description page
        """
        # Find the specific product link by its text
        product_link = (By.LINK_TEXT, product_name)
        self.click(product_link)
        from pages.product_description_page import ProductDescriptionPage
        return ProductDescriptionPage(self.driver)

    def click_cart_icon(self):
        """
        Click the shopping cart icon to go to cart page.
        
        Returns:
            CartPage: Instance of cart page
        """
        self.click(self.CART_ICON)
        from pages.cart_page import CartPage
        return CartPage(self.driver)

    def get_cart_item_count(self):
        """
        Get the number of items in the cart from the cart badge.
        
        Returns:
            int: Number of items in cart, or 0 if badge not displayed
        """
        try:
            badge_text = self.get_text(self.CART_BADGE)
            return int(badge_text)
        except:
            return 0

    def sort_products(self, sort_option):
        """
        Sort products using the sort dropdown.
        
        Args:
            sort_option: Sort option value (e.g., "az", "za", "lohi", "hilo")
                        az = Name A to Z
                        za = Name Z to A
                        lohi = Price low to high
                        hilo = Price high to low
                        
        Returns:
            self: ProductListingPage instance for method chaining
        """
        dropdown_element = self.find_element(self.PRODUCT_SORT_DROPDOWN)
        select = Select(dropdown_element)
        select.select_by_value(sort_option)
        return self

    def get_all_product_names(self):
        """
        Get list of all product names displayed on the page.
        
        Returns:
            list: List of product name strings
        """
        product_elements = self.find_elements(self.INVENTORY_ITEM_NAMES)
        return [element.text for element in product_elements]

    def get_all_product_prices(self):
        """
        Get list of all product prices displayed on the page.
        
        Returns:
            list: List of product prices as floats
        """
        price_elements = self.find_elements(self.INVENTORY_ITEM_PRICES)
        # Remove dollar sign and convert to float
        return [float(element.text.replace("$", "")) for element in price_elements]

    def is_product_page_displayed(self):
        """
        Verify that the product listing page is displayed.
        
        Returns:
            bool: True if product page is displayed, False otherwise
        """
        return self.is_displayed(self.PRODUCT_SORT_DROPDOWN)

    def logout(self):
        """
        Logout from the application.
        
        Returns:
            LoginPage: Instance of login page after logout
        """
        self.click(self.BURGER_MENU)
        self.click(self.LOGOUT_LINK)
        from pages.login_page import LoginPage
        return LoginPage(self.driver)