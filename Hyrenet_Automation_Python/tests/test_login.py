"""
Login Test Cases
"""

import pytest
import time
from pages.login_page import LoginPage
from utils.config_reader import CONFIG


class TestLogin:
    """Login Test Suite"""
    
    def test_01_login_page_displayed(self, driver):
        """Test: Verify login page is displayed"""
        print("\n🧪 Test 1: Verify login page is displayed")
        login_page = LoginPage(driver)
        assert login_page.is_login_page_displayed(), "Login page should be displayed"
        print("✅ PASS: Login page is displayed")
    
    def test_02_successful_login(self, driver):
        """Test: Successful login with valid credentials"""
        print("\n🧪 Test 2: Successful login with valid credentials")
        login_page = LoginPage(driver)
        
        login_page.login(CONFIG['app_email'], CONFIG['app_password'])
        time.sleep(2)
        
        # Verify URL changed
        current_url = driver.current_url
        assert current_url != CONFIG['app_url'], "User should be redirected after login"
        print(f"✅ PASS: Successfully logged in, redirected to: {current_url}")
    
    def test_03_save_username(self, driver):
        """Test: Save username after login"""
        print("\n🧪 Test 3: Save username after login")
        login_page = LoginPage(driver)
        
        login_page.enter_email(CONFIG['app_email'])
        email_value = login_page.get_email_value()
        
        assert email_value == CONFIG['app_email'], "Email should be retained"
        print(f"✅ PASS: Username saved - {email_value}")
    
    def test_04_invalid_credentials(self, driver):
        """Test: Login with invalid credentials"""
        print("\n🧪 Test 4: Login with invalid credentials")
        login_page = LoginPage(driver)
        
        login_page.login("invalid@email.com", "wrongpassword")
        time.sleep(1)
        
        error_msg = login_page.get_error_message()
        assert error_msg != "", "Error message should be displayed"
        print(f"✅ PASS: Error message displayed - {error_msg}")
    
    def test_05_empty_credentials(self, driver):
        """Test: Empty credentials validation"""
        print("\n🧪 Test 5: Empty credentials validation")
        login_page = LoginPage(driver)
        
        login_page.click_login_button()
        time.sleep(1)
        
        error_msg = login_page.get_error_message()
        assert error_msg != "", "Validation error should show for empty fields"
        print(f"✅ PASS: Validation error shown - {error_msg}")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
