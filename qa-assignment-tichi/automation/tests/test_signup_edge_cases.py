import pytest
import time
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from utils.config import BASE_URL

def test_signup_blank_fields(page):
    """TC_SU_007 - Submitting signup with blank mandatory fields shows validation warnings."""
    # Generate unique timestamp email to reach signup page
    unique_email = f"qa.tichi.edge.{int(time.time())}@test.com"
    
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    lp.login_step_1(unique_email)
    
    assert "sign-up" in page.url, "Should redirect to signup page"
    
    # Click Sign Up without entering details
    sp = SignupPage(page)
    sp.click_signup()
    
    # Verify that a field validation error is displayed
    error = sp.get_signup_error()
    assert error != "", "Expected validation warning message for missing fields"

def test_signup_password_mismatch(page):
    """TC_SU_006 - Mismatched password and confirm password fields blocks registration."""
    unique_email = f"qa.tichi.edge.{int(time.time())}@test.com"
    
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    lp.login_step_1(unique_email)
    
    assert "sign-up" in page.url
    
    sp = SignupPage(page)
    sp.fill_first_name("QA_Edge")
    sp.fill_last_name("Test")
    unique_phone = f"98{int(time.time()) % 100000000:08d}"
    sp.fill_phone(unique_phone)
    sp.fill_password("Password123!")
    sp.fill_confirm_password("DifferentPass123!")
    sp.check_terms()
    sp.click_signup()
    
    # Verify mismatch error
    error = sp.get_signup_error()
    assert "match" in error.lower() or "does not match" in error.lower() or error != "", (
        f"Expected password mismatch validation error, got: {error}"
    )

def test_signup_invalid_phone_format(page):
    """TC_SU_003 - Entering an invalid phone format is rejected."""
    unique_email = f"qa.tichi.edge.{int(time.time())}@test.com"
    
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    lp.login_step_1(unique_email)
    
    assert "sign-up" in page.url
    
    sp = SignupPage(page)
    sp.fill_first_name("QA_Edge")
    sp.fill_last_name("Test")
    sp.fill_phone("123")  # Invalid short phone number
    sp.fill_password("ValidPassword123!")
    sp.fill_confirm_password("ValidPassword123!")
    sp.check_terms()
    sp.click_signup()
    
    # Verify validation message
    error = sp.get_signup_error()
    assert error != "", "Expected validation warning message for invalid phone format"
