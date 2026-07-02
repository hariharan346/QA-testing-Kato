# pyrefly: ignore [missing-import]
import pytest
import time
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from utils.config import BASE_URL

def test_signup_smoke_successful_registration(page):
    """TC_SU_001 - Signup smoke test using a unique email address to verify user registration flow."""
    # Generate unique timestamp email
    unique_email = f"qa.tichi.smoke.{int(time.time())}@test.com"
    
    # Start at login
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    
    # Enter email to trigger redirect to signup
    lp.login_step_1(unique_email)
    
    # Ensure redirected to signup
    assert "sign-up" in page.url, f"Expected signup redirection, got URL: {page.url}"
    
    # Sign up details
    sp = SignupPage(page)
    unique_phone = f"98{int(time.time()) % 100000000:08d}"
    sp.register_user(
        first_name="QA_Smoke",
        last_name="Test",
        phone=unique_phone,
        password="SecurePassword@123"
    )
    
    # Verify we land on account verification page
    is_success = sp.is_verification_page_visible()
    assert is_success, "Registration failed; check if 'Verify your account' message is displayed."
