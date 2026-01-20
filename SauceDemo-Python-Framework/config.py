"""
Configuration file for test automation framework.
Contains all configurable parameters like URLs, timeouts, and browser settings.
"""

# Base URL for the application under test
BASE_URL = "https://www.saucedemo.com/"

# Browser configuration - can be "chrome" or "firefox"
BROWSER = "chrome"

# Headless mode - run browser without GUI (True/False)
HEADLESS = False

# Implicit wait time (seconds) - global wait for element presence
IMPLICIT_WAIT = 10

# Explicit wait time (seconds) - for specific conditions
EXPLICIT_WAIT = 10

# Screenshot settings
SCREENSHOT_ON_FAILURE = True
SCREENSHOT_PATH = "screenshots/"

# Report settings
REPORT_PATH = "reports/"