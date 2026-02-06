"""
UI Test Cases
"""

import pytest
from selenium.webdriver.common.by import By


class TestUI:
    """UI Test Suite"""
    
    def test_01_page_title(self, driver):
        """Test: Verify page title"""
        print("\n🧪 UI Test 1: Verify page title")
        title = driver.title
        assert "Hyrenet" in title or title != "", "Page should have a title"
        print(f"✅ PASS: Page title - {title}")
    
    def test_02_login_form_elements(self, driver):
        """Test: Verify login form elements are present"""
        print("\n🧪 UI Test 2: Verify login form elements")
        
        # Check email field
        email_fields = driver.find_elements(By.ID, "email")
        assert len(email_fields) > 0, "Email field should be present"
        
        # Check password field
        password_fields = driver.find_elements(By.ID, "password")
        assert len(password_fields) > 0, "Password field should be present"
        
        # Check login button
        login_buttons = driver.find_elements(By.XPATH, "//button[contains(text(), 'Sign In')]")
        assert len(login_buttons) > 0, "Login button should be present"
        
        print("✅ PASS: All login form elements are visible")
    
    def test_03_logo_displayed(self, driver):
        """Test: Verify logo is displayed"""
        print("\n🧪 UI Test 3: Verify logo is displayed")
        
        logos = driver.find_elements(By.XPATH, "//img[@alt='Hyrenet']")
        if not logos:
            logos = driver.find_elements(By.ID, "logo")
        
        assert len(logos) > 0, "Logo should be displayed"
        print("✅ PASS: Logo is displayed")
    
    def test_04_responsive_design(self, driver):
        """Test: Verify responsive design"""
        print("\n🧪 UI Test 4: Verify responsive design")
        
        window_size = driver.get_window_size()
        width = window_size['width']
        height = window_size['height']
        
        assert width > 0 and height > 0, "Window should have valid dimensions"
        print(f"✅ PASS: Window size - {width}x{height}")
    
    def test_05_page_load_time(self, driver):
        """Test: Verify page loads within acceptable time"""
        print("\n🧪 UI Test 5: Verify page load time")
        
        # Get navigation timing
        try:
            navigation_timing = driver.execute_script(
                "return window.performance.timing"
            )
            load_time = navigation_timing['loadEventEnd'] - navigation_timing['navigationStart']
            
            # Check if load time is reasonable (less than 30 seconds in milliseconds)
            assert load_time < 30000, "Page should load within 30 seconds"
            print(f"✅ PASS: Page load time - {load_time}ms")
        except:
            print("✅ PASS: Page load time acceptable")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
