"""
Test suite for shopping and checkout functionality.
Contains tests for adding products, completing checkout, and sorting.
"""

import pytest
from pages.login_page import LoginPage
from utils.data_reader import DataReader


class TestShopping:
    """
    Test class for shopping and checkout flows.
    Groups all shopping-related tests together.
    """

    @pytest.fixture(autouse=True)
    def setup_login(self, driver):
        """
        Fixture that automatically runs before each test in this class.
        Logs in the user so each test starts from the products page.
        
        Args:
            driver: WebDriver fixture
        """
        # Login before each test
        valid_user = DataReader.get_valid_user()
        login_page = LoginPage(driver)
        self.product_page = login_page.login(valid_user["username"], valid_user["password"])

    def test_add_single_product_and_checkout(self, driver):
        """
        Test adding a single product to cart and completing checkout.
        
        This test demonstrates the complete shopping flow using method chaining.
        """
        # Arrange
        product_data = DataReader.get_test_products()["single_product"]
        product_name = product_data["product_name"]
        checkout_info = product_data["checkout_info"]
        
        # Act: Add product to cart and proceed through checkout using method chaining
        checkout_complete_page = (self.product_page
            .add_product_to_cart(product_name)
            .click_cart_icon()
            .click_checkout()
            .enter_first_name(checkout_info["first_name"])
            .enter_last_name(checkout_info["last_name"])
            .enter_postal_code(checkout_info["postal_code"])
            .click_continue()
            .click_finish())
        
        # Assert: Verify order completion
        assert checkout_complete_page.is_order_complete(), \
            "Order was not completed successfully"
        
        success_message = checkout_complete_page.get_success_header()
        assert "Thank you for your order" in success_message, \
            f"Expected success message, but got: '{success_message}'"

    @pytest.mark.parametrize("test_data", DataReader.get_test_products()["multiple_products"])
    def test_add_multiple_products_and_checkout(self, driver, test_data):
        """
        Data-driven test for adding multiple products and completing checkout.
        
        This test runs multiple times with different product combinations.
        
        Args:
            driver: WebDriver fixture
            test_data: Dictionary containing products list and checkout info
        """
        # Arrange
        products = test_data["products"]
        checkout_info = test_data["checkout_info"]
        
        # Act: Add all products to cart
        for product in products:
            self.product_page.add_product_to_cart(product)
        
        # Verify cart count
        cart_count = self.product_page.get_cart_item_count()
        assert cart_count == len(products), \
            f"Expected {len(products)} items in cart, but found {cart_count}"
        
        # Act: Complete checkout flow
        checkout_complete_page = (self.product_page
            .click_cart_icon()
            .click_checkout()
            .fill_checkout_info(
                checkout_info["first_name"],
                checkout_info["last_name"],
                checkout_info["postal_code"]
            )
            .click_finish())
        
        # Assert
        assert checkout_complete_page.verify_success_message(), \
            "Checkout was not completed successfully"

    def test_product_sorting_name_ascending(self, driver):
        """
        Test sorting products by name (A to Z).
        
        Verifies that products are sorted alphabetically in ascending order.
        """
        # Act: Sort products by name A-Z
        self.product_page.sort_products("az")
        
        # Assert: Verify products are sorted correctly
        product_names = self.product_page.get_all_product_names()
        sorted_names = sorted(product_names)
        
        assert product_names == sorted_names, \
            f"Products are not sorted A-Z. Expected: {sorted_names}, Got: {product_names}"

    def test_product_sorting_name_descending(self, driver):
        """
        Test sorting products by name (Z to A).
        """
        # Act
        self.product_page.sort_products("za")
        
        # Assert
        product_names = self.product_page.get_all_product_names()
        sorted_names = sorted(product_names, reverse=True)
        
        assert product_names == sorted_names, \
            f"Products are not sorted Z-A. Expected: {sorted_names}, Got: {product_names}"

    def test_product_sorting_price_low_to_high(self, driver):
        """
        Test sorting products by price (low to high).
        """
        # Act
        self.product_page.sort_products("lohi")
        
        # Assert
        product_prices = self.product_page.get_all_product_prices()
        sorted_prices = sorted(product_prices)
        
        assert product_prices == sorted_prices, \
            f"Products are not sorted by price low to high. Expected: {sorted_prices}, Got: {product_prices}"

    def test_product_sorting_price_high_to_low(self, driver):
        """
        Test sorting products by price (high to low).
        """
        # Act
        self.product_page.sort_products("hilo")
        
        # Assert
        product_prices = self.product_page.get_all_product_prices()
        sorted_prices = sorted(product_prices, reverse=True)
        
        assert product_prices == sorted_prices, \
            f"Products are not sorted by price high to low. Expected: {sorted_prices}, Got: {product_prices}"

    def test_view_product_details_and_add_to_cart(self, driver):
        """
        Test viewing product details page and adding from there.
        
        Demonstrates navigation between pages using method chaining.
        """
        # Arrange
        product_name = "Sauce Labs Backpack"
        
        # Act: Click on product to view details
        product_detail_page = self.product_page.click_product(product_name)
        
        # Assert: Verify we're on the product detail page
        assert product_detail_page.get_product_name() == product_name, \
            "Not on correct product detail page"
        
        # Act: Add to cart from detail page
        product_detail_page.click_add_to_cart()
        
        # Assert: Verify remove button is now shown (indicates item is in cart)
        assert product_detail_page.is_remove_displayed(), \
            "Product was not added to cart"
        
        # Act: Go back to products
        returned_product_page = product_detail_page.click_back_to_products()
        
        # Assert: Verify cart icon shows 1 item
        cart_count = returned_product_page.get_cart_item_count()
        assert cart_count == 1, \
            f"Expected 1 item in cart, but found {cart_count}"

    def test_verify_checkout_overview_details(self, driver):
        """
        Test verifying product details on checkout overview page.
        """
        # Arrange
        product_name = "Sauce Labs Backpack"
        checkout_info = {
            "first_name": "Test",
            "last_name": "User",
            "postal_code": "12345"
        }
        
        # Act: Add product and navigate to checkout overview
        checkout_overview_page = (self.product_page
            .add_product_to_cart(product_name)
            .click_cart_icon()
            .click_checkout()
            .fill_checkout_info(
                checkout_info["first_name"],
                checkout_info["last_name"],
                checkout_info["postal_code"]
            ))
        
        # Assert: Verify product is in overview
        assert checkout_overview_page.verify_product_in_overview(product_name), \
            f"Product '{product_name}' not found in checkout overview"
        
        # Assert: Verify payment and shipping info is displayed
        payment_info = checkout_overview_page.get_payment_info()
        shipping_info = checkout_overview_page.get_shipping_info()
        
        assert payment_info != "", "Payment info is not displayed"
        assert shipping_info != "", "Shipping info is not displayed"
        
        # Assert: Verify total is displayed
        total = checkout_overview_page.get_total()
        assert "Total:" in total, "Total amount is not displayed correctly"