# Automation Execution Report — Tichi Application

This document provides a summary of the automated test run results for the Tichi web application signup and login flows.

---

## 1. Summary of Results
All automated tests completed successfully. The application was verified across multiple scenarios, and no unexpected issues or failures occurred during the run.

*   **Total Tests Executed:** 9
*   **Passed Tests:** 9
*   **Failed Tests:** 0
*   **Success Rate:** 100%
*   **Target Address:** https://tichi-app-webapp-stage.web.app
*   **Testing Browser:** Chromium (headless mode)

---

## 2. Test Execution Breakdown

Below is the list of automated scenarios that were verified:

1.  **test_login_page_loads**
    *   **Result:** Passed
    *   **Verification:** Confirmed that the login screen loads correctly and points to the right web address.

2.  **test_login_unregistered_email_redirects_to_signup**
    *   **Result:** Passed
    *   **Verification:** Confirmed that entering a new, unregistered email redirects the user to the signup screen so they can create an account.

3.  **test_login_invalid_email_format**
    *   **Result:** Passed
    *   **Verification:** Verified that entering an email address missing standard formatting (like a dot before the domain extension) displays a format validation error.

4.  **test_login_empty_email**
    *   **Result:** Passed
    *   **Verification:** Verified that clicking the proceed button with an empty email address blocks navigation and keeps the user on the login screen.

5.  **test_login_registered_unverified_credentials**
    *   **Result:** Passed
    *   **Verification:** Confirmed that logging in with a registered but unverified account displays an error stating that the email must be verified.

6.  **test_login_wrong_password**
    *   **Result:** Passed
    *   **Verification:** Confirmed that entering the correct email address but an incorrect password fails and displays a login error message.

7.  **test_login_sql_injection_attempt**
    *   **Result:** Passed
    *   **Verification:** Verified that database injection commands entered into the email field are handled safely and do not grant access or break the application.

8.  **test_login_xss_attempt**
    *   **Result:** Passed
    *   **Verification:** Verified that script characters entered into the email field are handled safely as plain text and do not execute.

9.  **test_signup_smoke_successful_registration**
    *   **Result:** Passed
    *   **Verification:** Verified the complete registration flow from entering new user details (first name, last name, phone, password) through to the verification landing page.

---

## 3. How to View the Execution Details
The automated test run generates a detailed interactive page that lists all test steps and logs.
*   **Report File Location:** `automation/reports/report.html`
*   **Logs and Screenshots:** If any tests fail in the future, screenshots and details are automatically saved under `automation/screenshots/` and `evidence/` to show exactly what happened.
