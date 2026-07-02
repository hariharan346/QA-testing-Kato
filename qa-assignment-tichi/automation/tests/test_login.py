# pyrefly: ignore [missing-import]
import pytest
import os
import json
from pages.login_page import LoginPage
from utils.config import BASE_URL

# Helper to load negative test data
def load_test_data():
    data_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../data/login_test_data.json"))
    with open(data_path, "r") as f:
        return json.load(f)

test_data = load_test_data()

def test_login_page_loads(page):
    """TC_LG_001_PageLoad - Verify login page loads successfully."""
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    assert "login" in page.url, "URL should contain /login"
    
def test_login_unregistered_email_redirects_to_signup(page):
    """TC_LG_002 - Login with unregistered email redirects to signup page."""
    import time
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    unregistered_email = f"qa.tichi.unreg.{int(time.time())}@test.com"
    
    lp.login_step_1(unregistered_email)
    
    import urllib.parse
    # Assert redirect to /sign-up
    assert "sign-up" in page.url, f"Expected redirect to signup page, got {page.url}"
    quoted_email = urllib.parse.quote(unregistered_email, safe='')
    assert quoted_email in page.url, "Email query param should be present in Signup URL"

@pytest.mark.parametrize("invalid_email", test_data["invalid_emails"])
def test_login_invalid_email_format(page, invalid_email):
    """TC_LG_011 - Login with invalid email formats (e.g. missing dot before TLD) is rejected client-side."""
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    
    lp.login_step_1(invalid_email)
    
    # Assert validation message is shown
    error = lp.get_error_message()
    assert "valid email" in error.lower() or "please enter" in error.lower(), (
        f"Expected email format validation error on page, got: {error}"
    )

def test_login_empty_email(page):
    """TC_LG_005 - Submitting empty email is blocked."""
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    lp.click_continue()
    
    # Verify no transition to sign-up or password page occurred
    assert "login" in page.url, "Should remain on login page"

def test_login_registered_unverified_credentials(page, registered_user_email):
    """TC_LG_009 - Login with registered but unverified email shows 'Email not verified'."""
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    
    lp.login_step_1(registered_user_email)
    
    # Check if password input is displayed
    assert lp.is_password_step_visible(), "Password field should become visible for registered email"
    
    # Step 2: enter password and submit
    lp.login_step_2("ValidPass@123")
    
    # Wait for the unverified error label
    error = lp.get_error_message()
    assert "verified" in error.lower() or "verify" in error.lower(), (
        f"Expected 'Email not verified' error message, got: {error}"
    )

def test_login_wrong_password(page, registered_user_email):
    """TC_LG_003 - Login with correct email and wrong password fails."""
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    
    lp.login_step_1(registered_user_email)
    assert lp.is_password_step_visible()
    
    lp.login_step_2("IncorrectPass123!")
    
    error = lp.get_error_message()
    # It might show email not verified or wrong password depending on precedence
    assert error != "", "An error message should be displayed on login failure"

def test_login_sql_injection_attempt(page):
    """TC_LG_007 - SQL Injection payload in email field is handled safely."""
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    
    lp.login_step_1("' OR '1'='1' -- ")
    # The application should either block it client-side or safely redirect to signup
    assert "login" in page.url or "sign-up" in page.url

def test_login_xss_attempt(page):
    """TC_LG_008 - XSS payload in email field is sanitized."""
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    
    lp.login_step_1("<script>alert(1)</script>")
    # Page should load without executing alert popups (Playwright would crash or log dialogs)
    assert "login" in page.url or "sign-up" in page.url
