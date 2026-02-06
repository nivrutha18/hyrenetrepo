# 🐍 Hyrenet Automation Framework - Python Version

A Selenium Pytest automation framework for testing the Hyrenet application using Python.

## 📋 Project Structure

```
Hyrenet_Automation_Python/
├── base/
│   ├── __init__.py
│   └── base_test.py              # Base test class with WebDriver setup
├── pages/
│   ├── __init__.py
│   └── login_page.py             # Login Page Object Model
├── tests/
│   ├── __init__.py
│   ├── test_login.py             # Login test cases
│   ├── test_ui.py                # UI test cases
│   └── test_functional.py        # Functional test cases
├── utils/
│   ├── __init__.py
│   └── config_reader.py          # Configuration reader
├── config.ini                    # Application configuration
├── requirements.txt              # Python dependencies
├── pytest.ini                    # Pytest configuration
├── run_tests.py                  # Test runner script
└── README.md                     # This file
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Step 1: Install Python Dependencies

```bash
cd /Users/mac/Desktop/Hyrenet_Automation_Python

# Install all required packages
pip install -r requirements.txt
```

**Dependencies installed:**
- `selenium==4.18.1` - Browser automation
- `pytest==7.4.3` - Test framework
- `pytest-html==4.1.1` - HTML reporting
- `webdriver-manager==4.0.1` - WebDriver management
- `python-dotenv==1.0.0` - Environment variables

### Step 2: Verify Installation

```bash
python -m pytest --version
python -c "from selenium import webdriver; print('Selenium OK')"
```

### Step 3: Configure Application Settings (Optional)

Edit `config.ini`:

```ini
app_url=https://app.hyrenet.in/
app_email=your.email@example.com
app_password=your.password
browser=chrome
headless=false
```

## 🧪 Running Tests

### Option 1: Auto Run with Dependencies Installation

```bash
# This will install dependencies and run all tests
cd /Users/mac/Desktop/Hyrenet_Automation_Python
python run_tests.py
```

### Option 2: Manual Test Execution

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_login.py -v

# Run specific test
pytest tests/test_login.py::TestLogin::test_01_login_page_displayed -v

# Run with HTML report
pytest tests/ -v --html=reports/test-report.html --self-contained-html

# Run tests in parallel (requires pytest-xdist)
pytest tests/ -v -n auto
```

### Option 3: Run Specific Test Suites

```bash
# Login tests only
pytest tests/test_login.py -v

# UI tests only
pytest tests/test_ui.py -v

# Functional tests only
pytest tests/test_functional.py -v
```

### Option 4: Run with Different Configurations

```bash
# Run with Firefox
pytest tests/ -v --browser=firefox

# Run in headless mode
pytest tests/ -v --headless

# Run with custom timeout
pytest tests/ -v --explicit-wait=30
```

## 📊 Test Report

After running tests, view the HTML report:

```bash
# macOS
open reports/test-report.html

# Linux
xdg-open reports/test-report.html

# Windows
start reports\test-report.html
```

## 📝 Test Cases

### Login Tests (test_login.py)
1. ✅ `test_01_login_page_displayed` - Verify login page loads
2. ✅ `test_02_successful_login` - Login with valid credentials
3. ✅ `test_03_save_username` - Username persistence
4. ✅ `test_04_invalid_credentials` - Invalid credentials handling
5. ✅ `test_05_empty_credentials` - Empty field validation

### UI Tests (test_ui.py)
1. ✅ `test_01_page_title` - Page title verification
2. ✅ `test_02_login_form_elements` - Form elements presence
3. ✅ `test_03_logo_displayed` - Logo visibility
4. ✅ `test_04_responsive_design` - Responsive layout
5. ✅ `test_05_page_load_time` - Page load performance

### Functional Tests (test_functional.py)
1. ✅ `test_01_remember_me_toggle` - Remember me feature
2. ✅ `test_02_forgot_password_navigation` - Forgot password flow
3. ✅ `test_03_password_visibility_toggle` - Password visibility
4. ✅ `test_04_form_submission` - Form data submission
5. ✅ `test_05_keyboard_navigation` - Keyboard interaction

## ⚙️ Configuration

### config.ini Options

| Parameter | Description | Default |
|-----------|-------------|---------|
| `app_url` | Application URL | https://app.hyrenet.in/ |
| `app_email` | Test user email | hyrenet+bugathon@guvi.in |
| `app_password` | Test user password | hyrenettest@123 |
| `browser` | Browser type | chrome |
| `headless` | Headless mode | false |
| `maximize` | Maximize window | true |
| `implicit_wait` | Implicit wait (seconds) | 10 |
| `explicit_wait` | Explicit wait (seconds) | 20 |
| `page_load_timeout` | Page load timeout (seconds) | 30 |

## 📂 Output Locations

- **Reports:** `reports/test-report.html`
- **Screenshots:** `screenshots/`
- **Test Output:** `reports/`

## 🔧 Advanced Usage

### Debugging Tests

```bash
# Run with verbose output
pytest tests/ -vv

# Run with print statements
pytest tests/ -v -s

# Run with traceback
pytest tests/ -v --tb=long
```

### Running Specific Tests

```bash
# By test name
pytest tests/ -v -k "login"

# By marker (if defined)
pytest tests/ -v -m login

# Stop at first failure
pytest tests/ -v -x

# Show slowest tests
pytest tests/ -v --durations=10
```

### Parallel Execution

```bash
# Run tests in parallel (requires pytest-xdist)
pip install pytest-xdist
pytest tests/ -v -n auto
```

## 🎓 Page Object Model (POM)

The framework uses POM for maintainability:

```python
# pages/login_page.py
class LoginPage:
    EMAIL_FIELD = (By.ID, "email")
    PASSWORD_FIELD = (By.ID, "password")
    
    def __init__(self, driver):
        self.driver = driver
    
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()
```

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'selenium'"

```bash
# Install missing packages
pip install -r requirements.txt
```

### Issue: "No such file or directory: 'config.ini'"

```bash
# Make sure you're in the correct directory
cd /Users/mac/Desktop/Hyrenet_Automation_Python

# Verify file exists
ls -la config.ini
```

### Issue: WebDriver errors

```bash
# Clear WebDriver cache
rm -rf ~/.wdm

# Remove and reinstall webdriver-manager
pip uninstall webdriver-manager -y
pip install webdriver-manager
```

### Issue: Browser window not opening

```bash
# Disable headless mode in config.ini
headless=false

# Or run with display
export DISPLAY=:0
pytest tests/
```

## 📚 Useful Commands

```bash
# Check Python version
python --version

# List installed packages
pip list

# Update packages
pip install --upgrade -r requirements.txt

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run tests and generate coverage
pip install pytest-cov
pytest tests/ --cov=. --cov-report=html
```

## 🎯 Test Execution Summary

When you run `python run_tests.py`, the script will:

1. ✅ Install all dependencies from `requirements.txt`
2. ✅ Create necessary directories (reports, screenshots)
3. ✅ Execute all tests using pytest
4. ✅ Generate HTML test report
5. ✅ Display test results summary
6. ✅ Show report location

## ✨ Key Features

- ✅ Page Object Model (POM)
- ✅ Pytest framework
- ✅ WebDriver Manager (auto-driver management)
- ✅ HTML test reports
- ✅ Configuration-driven tests
- ✅ Screenshot on failure
- ✅ Screenshot on success
- ✅ Cross-browser support
- ✅ Parallel test execution ready
- ✅ Comprehensive logging

## 📖 Resources

- [Selenium Python Docs](https://www.selenium.dev/documentation/webdriver/)
- [Pytest Documentation](https://docs.pytest.org/)
- [WebDriver Manager](https://github.com/SergeyPirogov/webdriver_manager)

## 📞 Support

For issues or questions:
1. Check the logs in `reports/`
2. Review screenshots in `screenshots/`
3. Check `config.ini` for correct settings
4. Ensure all dependencies are installed

---

**Framework Version:** 1.0.0  
**Python Version:** 3.8+  
**Last Updated:** February 6, 2026  
**Status:** Ready for Testing ✅
