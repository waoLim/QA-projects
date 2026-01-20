"""
Test suite for shopping cart functionality.
Contains tests for cart operations like adding, removing items, and navigation.
"""

import pytest
from pages.login_page import LoginPage
from utils.data_reader import DataReader


class TestCart:
    """
    Test class for shopping cart operations.
    Groups all cart-related tests together.
    """

    @pytest.fixture(autouse=True)
    def setup_login(self, driver):
        """
        Fixture that automatically runs before each test in this class.
        Logs in the user so each test starts from the products page.
        """
        valid_user = DataReader.get_valid_user()
        login_page = LoginPage(driver)
        self.product_page = login_page.login(valid_user["username"], valid_user["password"])

    def test_add_item_to_cart(self, driver):
        """
        Test adding a single item to the shopping cart.
        
        Verifies:
        - Item is added to cart
        - Cart badge shows correct count
        - Item appears in cart page
        """
        # Get product name
        product_name = DataReader.get_test_products()["single_product"]["product_name"]
        
        # Act: Add product to cart
        self.product_page.add_product_to_cart(product_name)
        
        # Assert: Verify cart count
        cart_count = self.product_page.get_cart_item_count()
        assert cart_count == 1, \
            f"Expected 1 item in cart, but found {cart_count}"
        
        # Act: Navigate to cart
        cart_page = self.product_page.click_cart_icon()
        
        # Assert: Verify product is in cart
        assert cart_page.verify_product_in_cart(product_name), \
            f"Product '{product_name}' not found in cart"

    def test_add_multiple_items_to_cart(self, driver):
        """
        Test adding multiple items to the shopping cart.
        """
        # Get product names
        product_dict = DataReader.get_test_products()
        products = product_dict["multiple_products"][1]["products"]
        
        # Act: Add multiple products
        for product in products:
            self.product_page.add_product_to_cart(product)
        
        # Assert: Verify cart count
        cart_count = self.product_page.get_cart_item_count()
        assert cart_count == len(products), \
            f"Expected {len(products)} items in cart, but found {cart_count}"
        
        # Act: Navigate to cart
        cart_page = self.product_page.click_cart_icon()
        
        # Assert: Verify all products are in cart
        cart_items = cart_page.get_cart_item_names()
        for product in products:
            assert product in cart_items, \
                f"Product '{product}' not found in cart"

    def test_remove_item_from_cart_on_products_page(self, driver):
        """
        Test removing an item from cart while on products page.
        
        This tests the remove functionality directly from the product listing.
        """
        # Get product name
        product_name = DataReader.get_test_products()["single_product"]["product_name"]
        
        # Act: Add product
        self.product_page.add_product_to_cart(product_name)
        
        # Assert: Verify item was added
        assert self.product_page.get_cart_item_count() == 1, \
            "Product was not added to cart"
        
        # Act: Remove product
        self.product_page.remove_product_from_cart(product_name)
        
        # Assert: Verify cart is empty
        cart_count = self.product_page.get_cart_item_count()
        assert cart_count == 0, \
            f"Expected empty cart, but found {cart_count} items"

    def test_remove_item_from_cart_page(self, driver):
        """
        Test removing an item from the cart page itself.
        """
        # Arrange
        product_name = "Sauce Labs Fleece Jacket"
        
        # Act: Add product and go to cart
        cart_page = (self.product_page
            .add_product_to_cart(product_name)
            .click_cart_icon())
        
        # Assert: Verify product is in cart
        assert cart_page.verify_product_in_cart(product_name), \
            "Product not found in cart before removal"
        
        # Act: Remove product from cart
        cart_page.remove_item(product_name)
        
        # Assert: Verify cart is empty
        assert cart_page.is_cart_empty(), \
            "Cart is not empty after removing all items"

    def test_remove_one_of_multiple_items(self, driver):
        """
        Test removing one item when cart has multiple items.
        """
        # Arrange
        product1 = "Sauce Labs Backpack"
        product2 = "Sauce Labs Bike Light"
        product_to_remove = product1
        product_to_keep = product2
        
        # Act: Add two products
        cart_page = (self.product_page
            .add_product_to_cart(product1)
            .add_product_to_cart(product2)
            .click_cart_icon())
        
        # Assert: Verify both items are in cart
        assert cart_page.get_cart_item_count() == 2, \
            "Expected 2 items in cart"
        
        # Act: Remove one item
        cart_page.remove_item(product_to_remove)
        
        # Assert: Verify only one item remains
        assert cart_page.get_cart_item_count() == 1, \
            "Expected 1 item in cart after removal"
        
        # Assert: Verify correct item was removed
        assert not cart_page.verify_product_in_cart(product_to_remove), \
            f"'{product_to_remove}' should be removed from cart"
        
        assert cart_page.verify_product_in_cart(product_to_keep), \
            f"'{product_to_keep}' should still be in cart"

    def test_continue_shopping_from_cart(self, driver):
        """
        Test 'Continue Shopping' button navigation from cart page.
        """
        # Arrange
        product_name = "Sauce Labs Onesie"
        
        # Act: Add product and go to cart
        cart_page = (self.product_page
            .add_product_to_cart(product_name)
            .click_cart_icon())
        
        # Act: Click continue shopping
        product_page = cart_page.click_continue_shopping()
        
        # Assert: Verify we're back on product page
        assert product_page.is_product_page_displayed(), \
            "Not redirected to products page after clicking Continue Shopping"
        
        # Assert: Verify item is still in cart
        cart_count = product_page.get_cart_item_count()
        assert cart_count == 1, \
            "Item was removed from cart unexpectedly"

    def test_empty_cart_checkout_attempt(self, driver):
        """
        Test that cart page displays correctly when empty.
        """
        # Act: Navigate to cart without adding any items
        cart_page = self.product_page.click_cart_icon()
        
        # Assert: Verify cart is empty
        assert cart_page.is_cart_empty(), \
            "Cart should be empty"
        
        # Note: The checkout button is still clickable even with empty cart
        # This is the actual behavior of the application

    def test_cart_item_count_badge(self, driver):
        """
        Test that cart badge accurately reflects the number of items.
        """
        # Assert: Initially cart should be empty
        initial_count = self.product_page.get_cart_item_count()
        assert initial_count == 0, \
            "Cart should be empty initially"
        
        # Act: Add first item
        self.product_page.add_product_to_cart("Sauce Labs Backpack")
        
        # Assert: Cart count should be 1
        assert self.product_page.get_cart_item_count() == 1, \
            "Cart count should be 1 after adding first item"
        
        # Act: Add second item
        self.product_page.add_product_to_cart("Sauce Labs Bike Light")
        
        # Assert: Cart count should be 2
        assert self.product_page.get_cart_item_count() == 2, \
            "Cart count should be 2 after adding second item"
        
        # Act: Remove one item
        self.product_page.remove_product_from_cart("Sauce Labs Backpack")
        
        # Assert: Cart count should be 1
        assert self.product_page.get_cart_item_count() == 1, \
            "Cart count should be 1 after removing one item"
        
        # Act: Remove last item
        self.product_page.remove_product_from_cart("Sauce Labs Bike Light")
        
        # Assert: Cart count should be 0
        final_count = self.product_page.get_cart_item_count()
        assert final_count == 0, \
            "Cart count should be 0 after removing all items"