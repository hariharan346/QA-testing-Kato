from pages.base_page import BasePage
# pyrefly: ignore [missing-import]
from utils.config import LOCATORS

class SignupPage(BasePage):
    """Page Object Model for the Tichi Signup page."""
    
    def fill_first_name(self, name: str):
        self.fill_field(LOCATORS["first_name_input"], name)
        
    def fill_last_name(self, name: str):
        self.fill_field(LOCATORS["last_name_input"], name)
        
    def fill_phone(self, phone: str):
        self.fill_field(LOCATORS["phone_input"], phone)
        
    def fill_password(self, password: str):
        self.fill_field(LOCATORS["signup_password_input"], password)
        
    def fill_confirm_password(self, password: str):
        self.fill_field(LOCATORS["confirm_password_input"], password)
        
    def check_terms(self):
        # Click terms checkbox button
        self.click_element(LOCATORS["terms_checkbox"], force=True)
        
    def click_signup(self):
        self.click_element(LOCATORS["signup_button"])
        
    def register_user(self, first_name: str, last_name: str, phone: str, password: str):
        self.fill_first_name(first_name)
        if last_name:
            self.fill_last_name(last_name)
        if phone:
            self.fill_phone(phone)
        self.fill_password(password)
        self.fill_confirm_password(password)
        self.check_terms()
        self.click_signup()
        try:
            self.page.wait_for_function(
                "() => !!document.querySelector('.text-red-500') || document.body.innerText.includes('Verify your account')",
                timeout=5000
            )
        except Exception:
            pass
        
    def is_verification_page_visible(self, timeout: int = 15000) -> bool:
        return self.wait_for_selector(LOCATORS["verification_header"], timeout=timeout)
        
    def get_signup_error(self, timeout: int = 3000) -> str:
        # Check custom DOM error labels first
        if self.wait_for_selector(LOCATORS["error_message"], timeout=1000):
            return self.get_text(LOCATORS["error_message"])
        # Wait briefly for browser native validation UI state to update
        self.page.wait_for_timeout(500)
        # Fallback to browser native validation states
        try:
            return self.page.evaluate('''() => {
                const el = document.getElementById('phoneNumber') || document.querySelector('input:invalid');
                return el ? el.validationMessage : '';
            }''')
        except Exception:
            return ""
