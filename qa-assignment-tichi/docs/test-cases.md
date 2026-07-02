# Manual Test Cases — Tichi Application

This document lists the manual test cases designed to validate the Signup and Login features of the Tichi web application.

---

## 1. Environment Details
*   **Target Application URL:** https://tichi-app-webapp-stage.web.app
*   **Scope:** Functional flow, invalid data entry, boundaries, basic security, page responsiveness, and alignment.
*   **Testing Viewports:** Desktop (standard monitor layout) and Mobile (simulated mobile screen width).

---

## 2. Signup Flow Test Cases

| Test Case ID | Description | Steps to Perform | Expected Result | Priority | Severity |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **TC_SU_001** | Register with valid, unique details | 1. Navigate to the Signup page.<br>2. Enter a first name, last name, phone number, and a unique email address.<br>3. Enter a strong password and confirm it.<br>4. Check the terms and conditions checkbox.<br>5. Click "Sign Up". | The registration request is processed successfully. The user is transitioned to the "Verify your account" screen. | High | High |
| **TC_SU_002** | Register with an email already in use | 1. Navigate to the Signup page.<br>2. Fill in the form using an email address that is already registered.<br>3. Click "Sign Up". | The application blocks the registration and displays an error message stating "User Already Exists". | High | High |
| **TC_SU_003** | Register with invalid email format | 1. Navigate to the Signup page.<br>2. Enter an improperly formatted email (for example, missing the domain dot or the symbol).<br>3. Fill in the other fields with valid information.<br>4. Click "Sign Up". | The form prevents submission and displays an inline validation message asking for a valid email address. | High | Medium |
| **TC_SU_004** | Password field character masking | 1. Navigate to the Signup page.<br>2. Type characters into the Password and Confirm Password fields. | The typed characters are hidden behind dots or asterisks for privacy. | Medium | High |
| **TC_SU_005** | Weak/short password validation | 1. Navigate to the Signup page.<br>2. Enter a password that is too short (less than 8 characters).<br>3. Click "Sign Up". | The form prevents submission and displays a message explaining the password requirements. | High | Medium |
| **TC_SU_006** | Password and Confirm Password mismatch | 1. Enter "ValidPassword123" in the Password field.<br>2. Enter "DifferentPassword123" in the Confirm Password field.<br>3. Click "Sign Up". | The form blocks submission and displays an error message stating that the passwords do not match. | High | Medium |
| **TC_SU_007** | Submit with all fields left blank | 1. Navigate to the Signup page.<br>2. Leave all fields empty.<br>3. Click "Sign Up". | The form prevents submission and highlights each empty mandatory field with a validation message. | High | Medium |
| **TC_SU_008** | Missing mandatory fields one by one | 1. Fill in all registration fields except for one required field (for example, leave First Name blank).<br>2. Click "Sign Up".<br>3. Repeat this process for each required field. | The form blocks submission and shows a validation message specifically for the field that was left empty. | High | Medium |
| **TC_SU_009** | Special characters or numbers in Name fields | 1. Enter names containing symbols or numbers.<br>2. Complete the remaining fields with valid details.<br>3. Click "Sign Up". | The system handles the names according to standard validation rules without causing an application crash. | Medium | Low |
| **TC_SU_010** | Field character limits (boundary testing) | 1. Enter an extremely long string of characters in the input fields.<br>2. Click "Sign Up". | The inputs enforce a character limit (either by stopping further typing or showing an error) without crashing. | Medium | Medium |
| **TC_SU_011** | Whitespace trimming in email input | 1. Enter a valid email address with spaces before and after it.<br>2. Click "Sign Up". | The application automatically trims the spaces and registers the email address correctly. | Medium | Low |
| **TC_SU_012** | SQL Injection attempt at Signup | 1. Enter SQL command characters into the input fields.<br>2. Click "Sign Up". | The inputs safely ignore or block the database commands; no server error or crash occurs. | High | High |
| **TC_SU_013** | XSS script injection attempt at Signup | 1. Enter a script tag payload into the Name fields.<br>2. Click "Sign Up". | The input is treated as simple text; the script does not run or execute in the browser. | High | High |
| **TC_SU_014** | Email address case sensitivity at Signup | 1. Register an account with an email containing uppercase letters.<br>2. Try to register another account using the exact same email in lowercase. | The system treats the email addresses as identical and blocks the second registration. | Medium | Medium |
| **TC_SU_015** | Mobile layout responsiveness | 1. Open the Signup page on a mobile device or small screen.<br>2. Inspect the fields, labels, and buttons. | The layout adjusts dynamically; fields do not overlap, and the signup button is fully visible and clickable. | Medium | Medium |
| **TC_SU_016** | Link to navigate to Login page | 1. Load the Signup page.<br>2. Click the link that says "Login" or "Already have an account". | The browser redirects successfully to the Login screen. | Medium | Medium |
| **TC_SU_017** | Copy and paste behavior in password fields | 1. Copy a password string to the clipboard.<br>2. Paste it into the Password and Confirm Password fields. | Pasting is allowed in both fields to support password managers and accessibility. | Medium | Low |
| **TC_SU_018** | Terms and Conditions checkbox validation | 1. Fill out the entire signup form with valid information.<br>2. Leave the terms and conditions checkbox unchecked.<br>3. Click "Sign Up". | The form prevents submission and displays a message stating that you must agree to the terms to proceed. | High | Medium |

---

## 3. Login Flow Test Cases

| Test Case ID | Description | Steps to Perform | Expected Result | Priority | Severity |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **TC_LG_001** | Login with valid registered credentials | 1. Navigate to the Login page.<br>2. Enter a registered email address.<br>3. Click "Continue".<br>4. Enter the correct password.<br>5. Click "Login". | The user is logged in successfully and redirected to the home dashboard. | High | High |
| **TC_LG_002** | Login with unregistered email address | 1. Navigate to the Login page.<br>2. Enter an email address that was never registered.<br>3. Click "Continue". | The application redirects the user to the Signup page with their email pre-filled to help them register. | High | High |
| **TC_LG_003** | Login with correct email but wrong password | 1. Enter a valid registered email and click "Continue".<br>2. Enter an incorrect password.<br>3. Click "Login". | The login attempt is rejected, and an error message is displayed on the screen. | High | High |
| **TC_LG_004** | Login with invalid email format (Known Defect) | 1. Navigate to the Login page.<br>2. Enter an invalid email format (for example, missing the domain dot).<br>3. Click "Continue". | **Expected:** The form blocks submission and displays a validation error.<br>**Actual (Defect):** The application allows the form to submit and contacts the backend server. | High | High |
| **TC_LG_005** | Submit with mandatory fields blank | 1. Navigate to the Login page.<br>2. Leave the email field blank.<br>3. Click "Continue". | The form prevents submission and highlights the email field with a validation message. | High | Medium |
| **TC_LG_006** | Password field character masking on Login | 1. Enter a registered email and click "Continue".<br>2. Type characters into the Password field. | The password characters are hidden behind dots or asterisks for privacy. | Medium | High |
| **TC_LG_007** | SQL Injection attempt at Login | 1. Enter SQL command characters into the email field.<br>2. Click "Continue". | The application handles the input safely; login is blocked, and no error messages or system details are exposed. | High | High |
| **TC_LG_008** | XSS script injection attempt at Login | 1. Enter a script tag payload into the email field.<br>2. Click "Continue". | The input is handled as text; the script does not execute in the browser. | High | High |
| **TC_LG_009** | Login with registered but unverified email | 1. Enter a registered email address that has not been verified yet.<br>2. Click "Continue".<br>3. Enter the correct password.<br>4. Click "Login". | The login attempt is blocked, and a clear error message stating "Email not verified" is displayed. | High | High |
| **TC_LG_010** | Session persistence after page reload | 1. Log in successfully with valid credentials.<br>2. Refresh the browser page. | The user session remains active, and the dashboard is still displayed without requesting login again. | High | Medium |
| **TC_LG_011** | Logout functionality validation | 1. Log in successfully.<br>2. Click the Logout button.<br>3. Try to navigate back to the dashboard using the browser's back button. | The user is logged out, and protected pages are blocked, requiring the user to log in again. | High | High |
| **TC_LG_012** | Link to navigate to Forgot Password | 1. Load the Login page.<br>2. Click the "Forgot Password?" link. | The application redirects the user to the password recovery screen. | Medium | Medium |
| **TC_LG_013** | Whitespace trimming in email input at Login | 1. Enter a valid registered email with spaces before and after it.<br>2. Click "Continue". | The application automatically trims the spacing and checks the email status correctly. | Medium | Low |
| **TC_LG_014** | Mobile layout responsiveness on Login | 1. Open the Login page on a mobile device viewport.<br>2. Inspect the fields and buttons. | The layout adjusts dynamically; the fields and the "Continue" button are fully visible and clickable. | Medium | Medium |
