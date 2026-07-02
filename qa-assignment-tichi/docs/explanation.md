# Quality Assurance Guide for Beginners

This guide explains core testing concepts using simple terms and everyday analogies. It is written for anyone new to software quality assurance.

---

## 1. Test Case
A test case is a step-by-step set of instructions designed to check if a specific feature of a website works correctly. It is like a recipe for a cake: it tells you what ingredients to use, what steps to follow, and what the cake should look and taste like when you are finished. 

For example, a test case for a login screen might tell you to type a correct email address, type the correct password, click the login button, and then verify that you are taken to your profile page.

---

## 2. Defect Report
A defect report is a formal document that explains a problem or bug found in the software. Think of it like a repair request you send to a mechanic: you describe what is wrong with the car, explain exactly when the issue happens (for example, when you turn the key), and describe what the car is doing instead of starting up. 

In software, a defect report helps programmers understand what went wrong, how they can see the error for themselves, and what needs to be fixed.

---

## 3. Severity vs Priority
These two terms describe how important a bug is, but they look at it from different angles:

*   **Severity** is about the technical damage the bug causes. If the entry door to a store is completely blocked and no one can enter, the severity is high. If a tiny picture on a wall inside the store is slightly tilted, the severity is low.
*   **Priority** is about how quickly the business needs to fix the bug. If the store's entry door is blocked, it must be fixed immediately, so it has high priority. However, if a key product has a misspelled price tag, even though it does not break the store, the owner might want to fix it immediately to prevent confusion, giving it high priority. A tilted picture, on the other hand, can wait, so it is low priority.

---

## 4. Page Object Model
The Page Object Model is a way of organizing automated test files. Imagine you are building a library catalog. Instead of writing the address of the library and the layout of the bookshelves inside every single book review, you create one directory that describes the library itself. 

In test automation, we create a single file that represents a web page (like the Login page) and list all the buttons and text boxes on it. If the design of the login page changes later, we only need to update this one representation file instead of rewriting all our individual test files.

---

## 5. Playwright
Playwright is a tool that allows a computer program to control a web browser automatically. It acts like a remote-control robot sitting in front of a computer. 

Instead of a human clicking buttons, typing text, and waiting for pages to load, Playwright sends commands to the browser to perform those actions automatically and extremely fast.

---

## 6. Pytest
Pytest is a testing framework for Python. Think of it like a school teacher grading spelling tests. 

Pytest collects all the test files, runs each test step-by-step, keeps track of which tests spelled everything correctly (passed) and which made errors (failed), and then gives you a report card showing the final score.

---

## 7. Test Automation
Test automation is the practice of using software programs to run tests automatically instead of having a human do it manually. It is like using an automatic dishwasher instead of washing every plate by hand. 

While you still have to set up the machine and load the plates, the dishwasher cleans everything much faster, saves time, and does the exact same job every single run.

---

## 8. Execution Report
An execution report is a summary of the test results generated after running a set of automated tests. It is like a medical health report after a checkup. 

It lists which parts of the system were examined, tells you if each check passed or failed, and provides notes and details about any issues that were discovered during the checkup.
