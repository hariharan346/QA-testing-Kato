from pages.base_page import BasePage
from utils.config import LOCATORS

class LoginPage(BasePage):
    """Page Object Model for the Tichi Login page."""
    
    def enter_email(self, email: str):
        self.fill_field(LOCATORS["email_input"], email)
        
    def click_continue(self):
        self.click_element(LOCATORS["continue_button"])
        
    def enter_password(self, password: str):
        self.fill_field(LOCATORS["password_input"], password)
        
    def click_login(self):
        self.click_element(LOCATORS["login_button"])
        
    def login_step_1(self, email: str):
        self.enter_email(email)
        self.click_continue()
        try:
            self.page.wait_for_function(
                "() => window.location.href.includes('sign-up') || !!document.querySelector('#password') || Array.from(document.querySelectorAll('.text-red-500')).some(el => el.innerText !== '*')",
                timeout=5000
            )
        except Exception:
            pass
        
    def login_step_2(self, password: str):
        self.enter_password(password)
        self.click_login()
        try:
            self.page.wait_for_function(
                "() => Array.from(document.querySelectorAll('.text-red-500')).some(el => el.innerText !== '*') || window.location.href.includes('dashboard')",
                timeout=5000
            )
        except Exception:
            pass
        
    def is_password_step_visible(self, timeout: int = 4000) -> bool:
        return self.wait_for_selector(LOCATORS["password_input"], timeout=timeout)
        
    def get_error_message(self, timeout: int = 3000) -> str:
        # Check both custom inline error block and Toast elements
        if self.wait_for_selector(LOCATORS["error_message"], timeout=timeout):
            return self.get_text(LOCATORS["error_message"])
        return ""
        
    def is_login_successful(self, timeout: int = 5000) -> bool:
        return self.wait_for_selector(LOCATORS["dashboard_indicator"], timeout=timeout)
