import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://tichi-app-webapp-stage.web.app")

# Real observed staging CSS / ID / role-based selectors
LOCATORS = {
    # Login Step 1
    "email_input": "#email",
    "continue_button": "button:has-text('Continue')",
    
    # Login Step 2 (Password step)
    "password_input": "#password",
    "login_button": "button:has-text('Login')",
    "error_message": "p.text-red-500, div.text-red-500, [role='alert']",
    "dashboard_indicator": "text=Dashboard, text=Welcome, [data-testid='dashboard']",
    
    # Signup Page
    "first_name_input": "#firstName",
    "last_name_input": "#lastName",
    "phone_input": "#phoneNumber",
    "signup_password_input": "#password",
    "confirm_password_input": "#confirmPassword",
    "terms_checkbox": "#remember, button[role='checkbox']",
    "signup_button": "button:has-text('Sign Up')",
    
    # Signup verification page
    "verification_header": "text=Verify your account",
    "signup_error": "text=User Already Exists, .text-red-500, .error"
}

# Load credentials from .env safely
TEST_EMAIL = os.getenv("TEST_EMAIL", "qa.tichi.valid@test.com")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "ValidPass@123")

INVALID_EMAIL_FORMATS = [
    "test@com"
]
