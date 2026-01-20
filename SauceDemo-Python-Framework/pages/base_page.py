"""
Base Page class containing common methods used across all page objects.
This class implements the foundation for the Page Object Model pattern.
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from config import EXPLICIT_WAIT


class BasePage:
    """
    Base class for all page objects.
    Contains common methods for interacting with web elements.
    """

    def __init__(self, driver):
        """
        Initialize the base page with WebDriver instance.
        
        Args:
            driver: Selenium WebDriver instance
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)

    def find_element(self, locator):
        """
        Find a single element using explicit wait.
        
        Args:
            locator: Tuple of (By.TYPE, "locator_value")
            
        Returns:
            WebElement: The found element
        """
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            return element
        except TimeoutException:
            raise TimeoutException(f"Element {locator} not found within {EXPLICIT_WAIT} seconds")

    def find_elements(self, locator):
        """
        Find multiple elements using explicit wait.
        
        Args:
            locator: Tuple of (By.TYPE, "locator_value")
            
        Returns:
            List of WebElements
        """
        try:
            elements = self.wait.until(EC.presence_of_all_elements_located(locator))
            return elements
        except TimeoutException:
            raise TimeoutException(f"Elements {locator} not found within {EXPLICIT_WAIT} seconds")

    def click(self, locator):
        """
        Click on an element after waiting for it to be clickable.
        
        Args:
            locator: Tuple of (By.TYPE, "locator_value")
            
        Returns:
            self: For method chaining
        """
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        return self

    def send_keys(self, locator, text):
        """
        Type text into an input field after waiting for it to be visible.
        
        Args:
            locator: Tuple of (By.TYPE, "locator_value")
            text: Text to type into the field
            
        Returns:
            self: For method chaining
        """
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()  # Clear existing text first
        element.send_keys(text)
        return self

    def get_text(self, locator):
        """
        Get text content from an element.
        
        Args:
            locator: Tuple of (By.TYPE, "locator_value")
            
        Returns:
            str: Text content of the element
        """
        element = self.find_element(locator)
        return element.text

    def is_displayed(self, locator):
        """
        Check if an element is displayed on the page.
        
        Args:
            locator: Tuple of (By.TYPE, "locator_value")
            
        Returns:
            bool: True if element is displayed, False otherwise
        """
        try:
            element = self.find_element(locator)
            return element.is_displayed()
        except TimeoutException:
            return False

    def wait_for_element(self, locator):
        """
        Wait for an element to be present on the page.
        
        Args:
            locator: Tuple of (By.TYPE, "locator_value")
            
        Returns:
            WebElement: The found element
        """
        return self.find_element(locator)

    def get_current_url(self):
        """
        Get the current page URL.
        
        Returns:
            str: Current URL
        """
        return self.driver.current_url

    def get_page_title(self):
        """
        Get the current page title.
        
        Returns:
            str: Page title
        """
        return self.driver.title