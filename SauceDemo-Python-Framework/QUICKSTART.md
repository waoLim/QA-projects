# Quick Start Guide

## Step-by-Step Setup

### 1. Create Project Structure

Create the following folders in your project directory:

```
mkdir pages tests test_data utils reports screenshots
```

### 2. Create __init__.py Files

Create empty `__init__.py` files in these folders:

**Windows:**
```bash
type nul > pages\__init__.py
type nul > tests\__init__.py
type nul > utils\__init__.py
```

**Mac/Linux:**
```bash
touch pages/__init__.py
touch tests/__init__.py
touch utils/__init__.py
```

### 3. Copy All Files

Copy all the provided files to their respective directories according to the project structure shown in README.md.

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- selenium (for browser automation)
- pytest (test framework)
- pytest-html (HTML reports)
- pytest-xdist (parallel execution)
- webdriver-manager (automatic driver management)

### 5. Run Your First Test

```bash
# Run all tests
pytest tests/ -v

# Run with HTML report
pytest tests/ --html=reports/report.html --self-contained-html

# Run specific test file
pytest tests/test_login.py -v

# Run in headless mode (no visible browser - faster!)
pytest tests/ --headless -v

# Run in parallel (4 workers - much faster!)
pytest tests/ -n 4 -v

# Run in parallel + headless (maximum speed!)
pytest tests/ -n 4 --headless -v

# Run in Firefox
pytest tests/ --browser=firefox -v
```

## Understanding the Framework

### Method Chaining Example

```python
# This is how tests flow naturally
login_page = LoginPage(driver)

checkout_complete = (login_page
    .enter_username("standard_user")
    .enter_password("secret_sauce")
    .click_login()                          # Returns ProductListingPage
    .add_product_to_cart("Sauce Labs Backpack")
    .click_cart_icon()                      # Returns CartPage
    .click_checkout()                       # Returns CheckoutYourInformationPage
    .enter_first_name("John")
    .enter_last_name("Doe")
    .enter_postal_code("12345")
    .click_continue()                       # Returns CheckoutOverviewPage
    .click_finish())                        # Returns CheckoutCompletePage

# Verify success
assert checkout_complete.verify_success_message()
```

### Data-Driven Testing Example

The framework reads test data from JSON files:

```python
# tests/test_login.py
@pytest.mark.parametrize("user_data", DataReader.get_invalid_users())
def test_login_with_invalid_credentials(self, driver, user_data):
    login_page = LoginPage(driver)
    login_page.enter_username(user_data["username"]) \
              .enter_password(user_data["password"]) \
              .click_login()
    
    assert login_page.is_error_displayed()
```

### Page Object Model Structure

```python
# pages/login_page.py
class LoginPage(BasePage):
    # Locators
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    
    # Methods
    def enter_username(self, username):
        self.send_keys(self.USERNAME_INPUT, username)
        return self  # Returns self for chaining
    
    def click_login(self):
        self.click(self.LOGIN_BUTTON)
        return ProductListingPage(self.driver)  # Returns next page
```

## Common Commands

### Running Tests

```bash
# All tests with verbose output
pytest tests/ -v

# Run in headless mode (no visible browser)
pytest tests/ --headless -v

# Run in parallel with 4 workers
pytest tests/ -n 4 -v

# Run parallel + headless (recommended for CI/CD)
pytest tests/ -n auto --headless -v

# Specific test class
pytest tests/test_login.py::TestLogin -v

# Specific test method
pytest tests/test_login.py::TestLogin::test_successful_login -v

# Run tests matching a pattern
pytest tests/ -k "login" -v

# Run with markers (if you add custom markers)
pytest tests/ -m "smoke" -v
```

### Generating Reports

```bash
# HTML report
pytest tests/ --html=reports/report.html --self-contained-html

# View the report
# Open reports/report.html in your browser
```

### Viewing Screenshots

When tests fail, screenshots are automatically saved to `screenshots/` folder.
```
