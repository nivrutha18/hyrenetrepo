"""
Login Page Object Model
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config_reader import CONFIG


class LoginPage:
    """Page Object for Login functionality"""
    
    # Locators - Based on actual page inspection
    EMAIL_FIELD = (By.ID, "email")
    PASSWORD_FIELD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "submit")  # First submit button is the login button
    ERROR_MESSAGE = (By.XPATH, "//div[@class='error-message'] | //*[contains(text(), 'Error')] | //*[contains(text(), 'error')]")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(text(), 'Forgot Password')]")
    REMEMBER_ME_CHECKBOX = (By.ID, "rememberMe")
    
    def __init__(self, driver):
        """Initialize Login Page with driver"""
        self.driver = driver
        self.wait = WebDriverWait(driver, CONFIG['explicit_wait'])
    
    def enter_email(self, email):
        """Enter email address with robust input method"""
        try:
            email_field = self.wait.until(EC.presence_of_element_located(self.EMAIL_FIELD))
            email_field.clear()
            email_field.send_keys(email)
            # Verify the text was entered
            entered_value = email_field.get_attribute("value")
            if entered_value != email:
                print(f"⚠️  First attempt failed, retrying...")
                email_field.send_keys(Keys.CONTROL + "a")  # Select all
                email_field.send_keys(email)
            print(f"📝 Entered email: {email}")
            return True
        except Exception as e:
            print(f"❌ Failed to enter email: {str(e)}")
            self._debug_page_elements()
            raise
    
    def enter_password(self, password):
        """Enter password with robust input method"""
        try:
            password_field = self.wait.until(EC.presence_of_element_located(self.PASSWORD_FIELD))
            password_field.clear()
            password_field.send_keys(password)
            # Verify the password was entered (by checking length)
            entered_value = password_field.get_attribute("value")
            if len(entered_value) != len(password):
                print(f"⚠️  First attempt failed, retrying...")
                password_field.send_keys(Keys.CONTROL + "a")  # Select all
                password_field.send_keys(password)
            print(f"🔐 Entered password (length: {len(entered_value)})")
            return True
        except Exception as e:
            print(f"❌ Failed to enter password: {str(e)}")
            self._debug_page_elements()
            raise
    
    def click_login_button(self):
        """Click login button"""
        login_button = self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON))
        login_button.click()
        print("🔓 Clicked login button")
    
    def login(self, email, password):
        """Perform login with email and password"""
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()
        print("✅ Login action performed")
    
    def get_error_message(self):
        """Get error message text"""
        try:
            error = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
            return error.text
        except:
            return ""
    
    def is_login_page_displayed(self):
        """Check if login page is displayed"""
        try:
            self.wait.until(EC.visibility_of_element_located(self.EMAIL_FIELD))
            return True
        except:
            return False
    
    def get_email_value(self):
        """Get current email field value"""
        email_field = self.driver.find_element(*self.EMAIL_FIELD)
        return email_field.get_attribute("value")
    
    def click_forgot_password(self):
        """Click forgot password link"""
        try:
            forgot_link = self.wait.until(EC.element_to_be_clickable(self.FORGOT_PASSWORD_LINK))
            forgot_link.click()
            print("🔗 Clicked forgot password link")
            return True
        except:
            return False
    
    def toggle_remember_me(self):
        """Toggle remember me checkbox"""
        try:
            checkbox = self.driver.find_element(*self.REMEMBER_ME_CHECKBOX)
            checkbox.click()
            return checkbox.is_selected()
        except:
            return False
    
    def _debug_page_elements(self):
        """Debug: Print all input and button elements on the page"""
        print("\n🔍 DEBUG: Page Elements Found:")
        try:
            # Find all input fields
            inputs = self.driver.find_elements(By.TAG_NAME, "input")
            print(f"   Total inputs: {len(inputs)}")
            for i, inp in enumerate(inputs):
                inp_type = inp.get_attribute("type")
                inp_id = inp.get_attribute("id")
                inp_name = inp.get_attribute("name")
                inp_placeholder = inp.get_attribute("placeholder")
                print(f"   [{i}] type={inp_type}, id={inp_id}, name={inp_name}, placeholder={inp_placeholder}")
            
            # Find all buttons
            buttons = self.driver.find_elements(By.TAG_NAME, "button")
            print(f"   Total buttons: {len(buttons)}")
            for i, btn in enumerate(buttons):
                print(f"   [{i}] text='{btn.text}', type='{btn.get_attribute('type')}'")
        except Exception as e:
            print(f"   Error during debug: {e}")
