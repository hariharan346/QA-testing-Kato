# Defect Report — Tichi Application

| Field | Details |
| :--- | :--- |
| **Defect ID** | BUG-001 |
| **Summary** | Login page accepts invalid email formats without blocking submission |
| **Reported By** | QA Specialist |
| **Date Reported** | 2026-07-02 |
| **Module** | Login |
| **Severity** | High |
| **Priority** | High |
| **Status** | Open |
| **Environment** | Staging — https://tichi-app-webapp-stage.web.app |

---

## 1. Description
The login page does not validate the format of the email address before allowing a user to submit the form. It accepts email addresses that are typed incorrectly (for example, missing the domain dot or the symbol) and forwards the request to the server instead of blocking it on the screen.

---

## 2. Steps to Reproduce
1. Navigate to the login page at `https://tichi-app-webapp-stage.web.app/login`.
2. In the Email field, enter an invalid email address format, such as `test@com` (missing the dot before the domain extension).
3. Click the "Continue" button.

---

## 3. Actual Result
The application accepts the incorrect email address, allows the submission to proceed, and attempts to contact the server. No warning or error is displayed to block the action on the screen.

---

## 4. Expected Result
The application should recognize that the email address is missing necessary components (such as the dot before the domain extension). It should block the submission immediately on the screen and display a message asking the user to enter a valid email address.

---

## 5. Severity & Priority Justification
*   **Severity: High** — The login form is a critical entrance point to the application. Accepting malformed email addresses without checking them first increases server workload and can lead to authentication complications.
*   **Priority: High** — Login is one of the most frequently used parts of the application. Fixing this validation issue ensures a smoother experience and prevents mistyped email submissions.

---

## 6. Suggested Fix
1. Add format checking to the email field on the login screen.
2. Use the same validation rules that are already working correctly on the signup screen.
3. If an entered email format is invalid, block the button click and show a warning message below the field.
