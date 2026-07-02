# Edge Case Testing Report — Tichi Application

This document lists initial and advanced edge cases to help testers thoroughly verify the signup and login features of the Tichi web application.

---

## 1. Basic Edge Cases

These scenarios cover common, simple user mistakes and formatting issues:

*   **Submitting entirely blank forms:** Try clicking the submit button before entering any information to verify that the application displays appropriate warnings and does not contact the server.
*   **Leaving only one required field empty:** Fill out all fields except one mandatory field (such as the first name or phone number) and try to submit, verifying that a specific warning is shown for the missing item.
*   **Spaces before and after text inputs:** Enter spaces at the beginning or end of your name or email address and submit, verifying that the system automatically trims the spaces and registers or logs you in successfully.
*   **Simple email formatting mistakes:** Test entering emails missing the symbol, missing the domain extension, or containing multiple symbols to verify that they are blocked on the screen.
*   **Phone number formatting edge case:** The current UI does not display a visible error message when an excessively short phone number (e.g., "123") is entered; the form proceeds without validation feedback. This is recorded as a known behavior and may need a fix if strict validation is required.

---

## 2. Advanced Formatting and Boundary Cases

These scenarios check how the system handles extreme input values:

*   **Extremely long inputs:** Try typing a first name or last name that is hundreds of characters long to verify that the system enforces a maximum character limit without breaking.
*   **Extremely short inputs:** Enter a name containing only one or two characters to check if the system accepts it or displays a minimum length warning.
*   **Password and confirm password mismatch:** Try typing a valid password but entering a different value in the confirm password field to ensure the mismatch is caught.
*   **Password strength requirements:** Test entering a password that is too short or lacks numbers and symbols to verify that the system enforces security requirements.
*   **Varying phone number lengths:** Enter phone numbers that are too short or too long to verify that the application blocks the submission.

---

## 3. Browser and User Interaction Cases

These scenarios verify how the application behaves during unexpected browser actions:

*   **Password autofill compatibility:** Use a browser password manager to automatically fill in saved credentials on the login screen to verify that the fields accept the information correctly.
*   **Double-clicking submit buttons:** Click the submit or sign-up button multiple times in rapid succession to ensure the application only processes the request once and does not create duplicate accounts.
*   **Page refresh mid-transaction:** Refresh the browser page immediately after clicking submit while the server is loading to verify that it handles the action gracefully.
*   **Using browser back navigation:** Try navigating back using the browser back button after a successful login or logout to confirm that security sessions are preserved.
*   **Zooming the page layout:** Increase the browser page zoom to check if the form remains visible and clickable.

---

## 4. Network and Server Cases

These scenarios test the application's resilience under unstable network conditions:

*   **Slow internet speed simulation:** Test submitting forms under a simulated slow network connection to verify that the buttons show a loading state and do not time out prematurely.
*   **Internet disconnection mid-click:** Disconnect from the internet immediately after clicking continue or submit to verify that the application shows a helpful error message instead of freezing or crashing.
*   **Handling server downtime:** Simulate a scenario where the backend database or server is unavailable to verify that the frontend displays a generic error message rather than exposing technical logs.

---

## 5. Security Input Cases

These scenarios check the security filters of the input fields:

*   **Database command injection:** Type common database command characters into the email or password fields to ensure that the system treats them as plain text and blocks unauthorized access.
*   **Script code injection:** Enter browser script codes into the name fields to ensure that the text is sanitized and does not execute in the browser.

---

## 6. Accessibility Cases

These scenarios ensure that the application is usable by everyone:

*   **Keyboard-only navigation:** Use the Tab key to navigate through the fields and buttons without a mouse to verify that the navigation order is logical and the highlighted focus is clearly visible.
*   **Screen reader compatibility:** Inspect the input elements to ensure they have descriptive labels so that assistive screen readers can describe them clearly to visually impaired users.
