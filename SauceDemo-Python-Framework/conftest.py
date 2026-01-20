"""
Pytest configuration file containing fixtures and hooks.
Fixtures are reusable components that provide setup and teardown for tests.
"""

import pytest
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from config import BASE_URL, BROWSER, IMPLICIT_WAIT, SCREENSHOT_PATH, HEADLESS


def pytest_addoption(parser):
    """
    Add custom command-line options for pytest.
    This allows users to specify browser type and headless mode when running tests.
    
    Usage: 
        pytest --browser=firefox
        pytest --headless
        pytest --browser=chrome --headless
    """
    parser.addoption(
        "--browser",
        action="store",
        default=BROWSER,
        help="Browser to run tests on: chrome or firefox"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=HEADLESS,
        help="Run tests in headless mode (no browser GUI)"
    )


@pytest.fixture(scope="function")
def driver(request):
    """
    WebDriver fixture that initializes and quits the browser for each test.
    
    Scope: function - Creates a new browser instance for each test function
    This ensures test isolation and prevents tests from affecting each other.
    
    Args:
        request: Pytest request object to access command-line options
        
    Yields:
        WebDriver: Selenium WebDriver instance
    """
    # Get browser choice and headless mode from command line or use defaults
    browser_name = request.config.getoption("--browser").lower()
    headless = request.config.getoption("--headless")
    
    # Initialize the appropriate WebDriver based on browser choice
    if browser_name == "chrome":
        # Configure Chrome options
        chrome_options = ChromeOptions()

        prefs = {
            # This disables the specific "password compromised" warning
            "profile.password_manager_leak_detection": False,
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "safebrowsing.enabled": False 
        }
        
        if headless:
            chrome_options.add_argument("--headless=new")  # Use new headless mode
            chrome_options.add_argument("--disable-gpu")  # Disable GPU for headless
            chrome_options.add_argument("--no-sandbox")  # Required for some environments
            chrome_options.add_argument("--disable-dev-shm-usage")  # Overcome limited resource problems
        
        # Additional options for stability
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--start-maximized")
        chrome_options.add_experimental_option("prefs", prefs)
        chrome_options.add_argument("--disable-features=PasswordLeakDetection")
        
        # Using webdriver-manager to automatically download and manage ChromeDriver
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
    elif browser_name == "firefox":
        # Configure Firefox options
        firefox_options = FirefoxOptions()
        
        if headless:
            firefox_options.add_argument("--headless")
        
        # Using webdriver-manager to automatically download and manage GeckoDriver
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=firefox_options)
        
    else:
        raise ValueError(f"Unsupported browser: {browser_name}. Use 'chrome' or 'firefox'")
    
    # Configure browser settings
    driver.implicitly_wait(IMPLICIT_WAIT)  # Set implicit wait time
    
    # Maximize window (important even for headless for proper rendering)
    if not headless:
        driver.maximize_window()
    else:
        # Set window size for headless mode to ensure consistent rendering
        driver.set_window_size(1920, 1080)
    
    driver.get(BASE_URL)  # Navigate to the base URL
    
    # Yield the driver to the test
    # Everything before yield is setup, everything after is teardown
    yield driver
    
    # Teardown: Quit the browser after the test completes
    driver.quit()


@pytest.fixture(scope="function")
def setup(driver):
    """
    Additional setup fixture that can be used if tests need extra setup.
    Currently just returns the driver but can be extended.
    
    Args:
        driver: WebDriver fixture
        
    Returns:
        WebDriver: The same driver instance
    """
    return driver


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Pytest hook to capture test results and take screenshots on failure.
    
    This hook runs after each test phase (setup, call, teardown) and allows
    us to access the test result to determine if it failed.
    
    Args:
        item: Test item
        call: Test call information
    """
    # Execute all other hooks to obtain the report object
    outcome = yield
    report = outcome.get_result()
    
    # Check if the test failed during the call phase (not setup/teardown)
    if report.when == "call" and report.failed:
        # Get the driver fixture from the test
        driver = item.funcargs.get('driver')
        if driver:
            # Create screenshots directory if it doesn't exist
            os.makedirs(SCREENSHOT_PATH, exist_ok=True)
            
            # Generate screenshot filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_name = f"failure_{item.name}_{timestamp}.png"
            screenshot_path = os.path.join(SCREENSHOT_PATH, screenshot_name)
            
            # Take and save screenshot
            driver.save_screenshot(screenshot_path)
            print(f"\nScreenshot saved: {screenshot_path}")


@pytest.fixture(scope="session")
def test_data():
    """
    Fixture to load test data files once per test session.
    This is more efficient than loading data for each test.
    
    Returns:
        dict: Dictionary containing loaded test data
    """
    from utils.data_reader import DataReader
    
    return {
        "users": DataReader.get_test_users(),
        "products": DataReader.get_test_products()
    }