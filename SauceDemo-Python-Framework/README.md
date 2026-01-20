# SauceDemo Test Automation Framework

A test automation framework for [saucedemo.com](https://www.saucedemo.com) using Python, Selenium WebDriver, and Pytest with Page Object Model pattern.

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Chrome or Firefox browser installed

## 🚀 Setup Instructions

### 1. Clone or Download the Project

Create a new directory for your project and set up the following structure:

```
saucedemo-framework/
├── pages/
├── tests/
├── test_data/
├── utils/
├── reports/
├── screenshots/
├── conftest.py
├── config.py
├── requirements.txt
└── README.md
```

### 2. Install Dependencies

Open terminal/command prompt in the project directory and run:

```bash
pip install -r requirements.txt
```

### 3. Download WebDriver

The framework uses `webdriver-manager` which automatically downloads the appropriate driver for your browser.

## 🏗️ Project Structure

```
saucedemo-framework/
│
├── pages/                          # Page Object classes
│   ├── __init__.py
│   ├── base_page.py               # Base class with common methods
│   ├── login_page.py              # Login page object
│   ├── product_listing_page.py    # Products page object
│   ├── product_description_page.py # Product details page
│   ├── cart_page.py               # Shopping cart page
│   ├── checkout_info_page.py      # Checkout information page
│   ├── checkout_overview_page.py  # Checkout overview page
│   └── checkout_complete_page.py  # Order confirmation page
│
├── tests/                          # Test cases
│   ├── __init__.py
│   ├── test_login.py              # Login tests
│   ├── test_shopping.py           # Shopping flow tests
│   └── test_cart.py               # Cart operations tests
│
├── test_data/                      # Test data files
│   ├── users.json                 # User credentials
│   └── products.json              # Product test data
│
├── utils/                          # Utility functions
│   ├── __init__.py
│   └── data_reader.py             # Helper to read test data
│
├── reports/                        # Test reports (auto-generated)
├── screenshots/                    # Failure screenshots (auto-generated)
├── conftest.py                     # Pytest fixtures
├── config.py                       # Configuration settings
├── requirements.txt                # Python dependencies
├── README.md                       # This file
└── QUICKSTART.md                   # Quick setup guide
```

## ▶️ Running Tests

### Run All Tests

```bash
pytest tests/
```

### Run Specific Test File

```bash
pytest tests/test_login.py
```

### Run with HTML Report

```bash
pytest tests/ --html=reports/report.html --self-contained-html
```

### Run in Headless Mode

```bash
# Run without visible browser (faster, good for CI/CD)
pytest tests/ --headless -v
```

### Run in Parallel

```bash
# Run with 4 parallel workers (much faster)
pytest tests/ -n 4 -v

# Auto-detect optimal number of workers
pytest tests/ -n auto -v

# Parallel + Headless (recommended for speed)
pytest tests/ -n 4 --headless -v
```

### Run in Firefox

```bash
pytest tests/ --browser=firefox
```

### Run with Verbose Output

```bash
pytest tests/ -v
```

### Run Specific Test

```bash
pytest tests/test_login.py::test_successful_login
```

### Combine Options

```bash
# Full speed: parallel + headless + HTML report
pytest tests/ -n auto --headless --html=reports/report.html --self-contained-html -v
```

## 🎯 Test Cases Covered

### Login Tests (`test_login.py`)
- ✅ Successful login with valid credentials
- ❌ Failed login with invalid credentials (data-driven)
- ❌ Login with locked out user

### Shopping Tests (`test_shopping.py`)
- 🛒 Add single product and complete checkout
- 🛒 Add multiple products and complete checkout (data-driven)
- 🔀 Sort products and verify order

### Cart Tests (`test_cart.py`)
- ➕ Add items to cart
- ➖ Remove items from cart
- 🔄 Continue shopping from cart

## 📊 Reports and Screenshots

- **HTML Reports**: Generated in `reports/` folder after each test run
- **Screenshots**: Automatically captured on test failure in `screenshots/` folder
- Screenshot naming: `failure_<test_name>_<timestamp>.png`

## 🔧 Configuration

Edit `config.py` to modify:

```python
BASE_URL = "https://www.saucedemo.com/"
BROWSER = "chrome"  # or "firefox"
HEADLESS = False    # Set to True for headless mode
IMPLICIT_WAIT = 10
EXPLICIT_WAIT = 10
```

Or use command-line arguments:

```bash
pytest tests/ --browser=firefox --headless
```

## 📝 Test Data

Test data is stored in JSON format in the `test_data/` folder:

### `users.json`
Contains user credentials for different test scenarios

### `products.json`
Contains product information and checkout data
```
