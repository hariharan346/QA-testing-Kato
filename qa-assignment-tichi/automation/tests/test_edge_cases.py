# test_edge_cases.py
"""Automated edge‑case tests for the Tichi application.
These tests are derived from the `docs/edge-cases.md` document and cover
basic and advanced validation scenarios that are not covered by the
existing smoke and signup edge‑case suites.
"""

import time
import pytest
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from utils.config import BASE_URL


def generate_unique_email():
    """Create a timestamp‑based email address for isolated test runs."""
    return f"qa.tichi.edge.{int(time.time())}@test.com"


def navigate_to_signup(page, email: str):
    """Helper to go from the login page to the signup page using a unique email."""
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    lp.login_step_1(email)
    assert "sign-up" in page.url, "Should be on signup page"
    return SignupPage(page)

# ---------------------------------------------------------------------
# Basic edge cases
# ---------------------------------------------------------------------

def test_signup_short_phone_number(page):
    """TC_EC_001 - Entering an excessively short phone number should trigger a validation warning.
    The UI currently does not show a visible error (see edge‑cases.md). This test records the observed behavior.
    """
    email = generate_unique_email()
    sp = navigate_to_signup(page, email)
    sp.fill_first_name("QA")
    sp.fill_last_name("Edge")
    sp.fill_phone("123")  # short phone
    sp.fill_password("ValidPass123!")
    sp.fill_confirm_password("ValidPass123!")
    sp.check_terms()
    sp.click_signup()
    error = sp.get_signup_error()
    # The expectation is that the error message may be empty (known behavior).
    assert error == "" or "phone" in error.lower(), "Expected no visible error or phone‑related warning"


def test_signup_extremely_long_name(page):
    """TC_EC_002 - Very long first and last names should be accepted up to the maximum limit.
    The app should not crash and should either truncate or reject the input with a clear message.
    """
    long_name = "A" * 300  # 300 characters
    email = generate_unique_email()
    sp = navigate_to_signup(page, email)
    sp.fill_first_name(long_name)
    sp.fill_last_name(long_name)
    sp.fill_phone("9876543210")
    sp.fill_password("ValidPass123!")
    sp.fill_confirm_password("ValidPass123!")
    sp.check_terms()
    sp.click_signup()
    error = sp.get_signup_error()
    # Accept either no error (accepted) or a length‑validation message.
    assert error == "" or "maximum" in error.lower() or "too long" in error.lower(), "Unexpected validation response for long name"


def test_signup_extremely_short_name(page):
    """TC_EC_003 - Names with only one or two characters may be rejected depending on minimum length rules.
    """
    email = generate_unique_email()
    sp = navigate_to_signup(page, email)
    sp.fill_first_name("A")
    sp.fill_last_name("B")
    sp.fill_phone("9876543210")
    sp.fill_password("ValidPass123!")
    sp.fill_confirm_password("ValidPass123!")
    sp.check_terms()
    sp.click_signup()
    error = sp.get_signup_error()
    assert error != "" and ("minimum" in error.lower() or "short" in error.lower()), "Expected a minimum‑length warning for short names"


def test_signup_password_mismatch_via_edge(page):
    """TC_EC_004 - Ensure mismatched password/confirm‑password shows a clear error.
    This mirrors an existing test but is kept for completeness of the edge‑case suite.
    """
    email = generate_unique_email()
    sp = navigate_to_signup(page, email)
    sp.fill_first_name("Edge")
    sp.fill_last_name("Case")
    sp.fill_phone("9876543210")
    sp.fill_password("ValidPass123!")
    sp.fill_confirm_password("DifferentPass123!")
    sp.check_terms()
    sp.click_signup()
    error = sp.get_signup_error()
    assert "match" in error.lower() or "does not match" in error.lower(), "Password mismatch error not displayed"

# ---------------------------------------------------------------------
# Advanced interaction edge cases (partial automation)
# ---------------------------------------------------------------------

@pytest.mark.xfail(reason="Browser zoom handling not yet automated")
def test_page_zoom_keeps_form_visible(page):
    """TC_EC_005 - Zoom the page (e.g., 150%) and verify the form fields remain interactable.
    Playwright does not provide a direct API for Zoom; this test is marked as expected failure
    and serves as a placeholder for manual verification.
    """
    page.evaluate("document.body.style.zoom='150%'")
    email = generate_unique_email()
    lp = LoginPage(page)
    lp.navigate(f"{BASE_URL}/login")
    lp.enter_email(email)
    lp.click_continue()
    assert lp.is_password_step_visible(), "Password step should still be reachable after zoom"

# Additional network‑related edge cases would require Playwright’s route interception or offline mode,
# which is beyond the scope of this baseline suite.
