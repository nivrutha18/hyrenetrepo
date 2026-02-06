"""
Base Test Class for Selenium WebDriver tests
"""

import pytest
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from utils.config_reader import CONFIG


@pytest.fixture(scope="function")
def driver():
    """WebDriver fixture with setup and teardown"""
    driver_instance = BaseTest.initialize_driver()
    driver_instance.implicitly_wait(CONFIG['implicit_wait'])
    
    if CONFIG['maximize']:
        driver_instance.maximize_window()
    
    # Navigate to URL
    driver_instance.get(CONFIG['app_url'])
    
    yield driver_instance
    
    # Teardown
    if driver_instance:
        driver_instance.quit()


class BaseTest:
    """Base test class with WebDriver setup and teardown"""
    
    driver = None
    
    @staticmethod
    def initialize_driver():
        """Initialize WebDriver based on configuration"""
        browser = CONFIG['browser'].lower()
        
        if browser == 'chrome':
            options = webdriver.ChromeOptions()
            if CONFIG['headless']:
                options.add_argument('--headless')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-blink-features=AutomationControlled')
            
            try:
                driver_path = ChromeDriverManager().install()
                # Fix for macOS ARM64 - webdriver-manager returns wrong path
                if 'THIRD_PARTY_NOTICES' in driver_path:
                    driver_path = driver_path.replace('THIRD_PARTY_NOTICES.chromedriver', 'chromedriver')
                    driver_path = os.path.dirname(driver_path) + '/chromedriver'
                
                # Ensure execute permissions
                os.chmod(driver_path, 0o755)
                
                return webdriver.Chrome(
                    service=ChromeService(driver_path),
                    options=options
                )
            except Exception as e:
                print(f"ChromeDriver setup error: {e}")
                # Fallback to default Chrome
                return webdriver.Chrome(options=options)
        
        elif browser == 'firefox':
            options = webdriver.FirefoxOptions()
            if CONFIG['headless']:
                options.add_argument('--headless')
            
            return webdriver.Firefox(
                service=FirefoxService(GeckoDriverManager().install()),
                options=options
            )
        
        else:
            raise ValueError(f"Unsupported browser: {browser}")
    
    @staticmethod
    def take_screenshot(filename):
        """Take a screenshot and save to screenshots folder"""
        if BaseTest.driver:
            screenshot_path = os.path.join(
                CONFIG['screenshot_path'],
                f"{filename}_{datetime.now().strftime('%Y-%m-%d-%H-%M-%S')}.png"
            )
            os.makedirs(CONFIG['screenshot_path'], exist_ok=True)
            BaseTest.driver.save_screenshot(screenshot_path)
            print(f"📸 Screenshot saved: {screenshot_path}")
            return screenshot_path
        return None
    
    @staticmethod
    def wait_for_element(locator, timeout=None):
        """Wait for element to be visible"""
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        if timeout is None:
            timeout = CONFIG['explicit_wait']
        
        wait = WebDriverWait(BaseTest.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))
