"""
Debug Test - Inspect actual page elements
"""

import pytest
from selenium.webdriver.common.by import By


class TestDebug:
    """Debug tests to inspect actual page"""
    
    def test_debug_page_structure(self, driver):
        """Debug: Print all page elements"""
        print("\n" + "="*80)
        print("🔍 PAGE STRUCTURE DEBUG")
        print("="*80)
        
        print(f"\n📍 Current URL: {driver.current_url}")
        print(f"📄 Page Title: {driver.title}")
        
        # All input fields
        print("\n📝 INPUT FIELDS:")
        inputs = driver.find_elements(By.TAG_NAME, "input")
        for i, inp in enumerate(inputs):
            inp_type = inp.get_attribute("type")
            inp_id = inp.get_attribute("id")
            inp_name = inp.get_attribute("name")
            inp_class = inp.get_attribute("class")
            inp_placeholder = inp.get_attribute("placeholder")
            print(f"   [{i}] type={inp_type:<10} | id={inp_id:<20} | name={inp_name:<20} | class={inp_class:<30} | placeholder={inp_placeholder}")
        
        # All buttons
        print("\n🔘 BUTTONS:")
        buttons = driver.find_elements(By.TAG_NAME, "button")
        for i, btn in enumerate(buttons):
            btn_text = btn.text.strip()
            btn_type = btn.get_attribute("type")
            btn_id = btn.get_attribute("id")
            btn_class = btn.get_attribute("class")
            print(f"   [{i}] text='{btn_text:<20}' | type={btn_type:<10} | id={btn_id:<15} | class={btn_class}")
        
        # All links
        print("\n🔗 LINKS:")
        links = driver.find_elements(By.TAG_NAME, "a")
        for i, link in enumerate(links):
            link_text = link.text.strip()
            link_href = link.get_attribute("href")
            print(f"   [{i}] text='{link_text:<30}' | href='{link_href}'")
        
        # All form elements
        print("\n📋 FORMS:")
        forms = driver.find_elements(By.TAG_NAME, "form")
        print(f"   Total forms: {len(forms)}")
        for i, form in enumerate(forms):
            form_id = form.get_attribute("id")
            form_name = form.get_attribute("name")
            form_method = form.get_attribute("method")
            print(f"   [{i}] id={form_id}, name={form_name}, method={form_method}")
        
        print("\n" + "="*80)
        print("Recommended selectors based on findings above:")
        print("="*80)
        
        # Find email field
        if inputs:
            for inp in inputs:
                if inp.get_attribute("type") in ["email", "text"]:
                    inp_id = inp.get_attribute("id")
                    inp_name = inp.get_attribute("name")
                    if inp_id:
                        print(f"✓ Email selector: (By.ID, '{inp_id}')")
                    if inp_name:
                        print(f"✓ Email selector: (By.NAME, '{inp_name}')")
                    break
            
            for inp in inputs:
                if inp.get_attribute("type") == "password":
                    inp_id = inp.get_attribute("id")
                    inp_name = inp.get_attribute("name")
                    if inp_id:
                        print(f"✓ Password selector: (By.ID, '{inp_id}')")
                    if inp_name:
                        print(f"✓ Password selector: (By.NAME, '{inp_name}')")
                    break
        
        if buttons:
            for btn in buttons:
                btn_text = btn.text.strip()
                if btn_text.lower() in ['login', 'sign in', 'submit']:
                    print(f"✓ Login button selector: (By.XPATH, \"//button[contains(text(), '{btn_text}')]\")")
                    break
        
        print("="*80 + "\n")
