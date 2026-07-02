# Quality Assurance Assignment Submission — Tichi Application

This project contains the manual test design documents, a defect report, and automated browser tests for the Tichi web application signup and login processes. It is designed to be easily read, run, and verified.

---

## 1. What This Project Is
This folder contains all the materials required to verify the quality of the Tichi web application's signup and login screens. It includes a list of manual steps to check the pages, a formal report on a login issue, automated scripts that perform tests in a browser, and a simple guide explaining core testing concepts.

---

## 2. Folder Structure

*   **README.md** (This document) — A simple guide to understanding the project and running the tests.
*   **docs/** — This folder contains the written documentation:
    *   `test-cases.md` — A list of 32 manual checks to verify the screens.
    *   `defect-report.md` — A document explaining the login email validation issue.
    *   `execution-report.md` — A summary of the latest automated test run.
    *   `explanation.md` — A plain-language guide defining testing terms for beginners.
    *   `edge-cases.md` — A report detailing initial and advanced edge cases for testing.
*   **automation/** — This folder contains the code for the automated browser tests, organized into helper parts:
    *   `pages/` — Code representing the login and signup page screens.
    *   `tests/` — The actual test scenarios that run.
    *   `reports/` — The interactive results sheet generated after running the tests.

---

## 3. How to Run the Automated Tests (Step-by-Step)

Follow these steps to run the automated tests on your computer.

### Step 1: Open your computer's terminal or command prompt
Open the terminal or command window on your machine.

### Step 2: Navigate to this project folder
Change the folder in your terminal to this project directory:
```bash
cd qa-assignment-tichi
```

### Step 3: Install the required packages
Run the following command to download and install the testing tools:
```bash
pip install -r requirements.txt
```

### Step 4: Install the automated browser
Run this command to install the automated web browser used to execute the tests:
```bash
playwright install chromium
```

### Step 5: Run the tests
Execute this command to run the tests and generate the results report:
```bash
pytest automation
```

Once the command finishes, a detailed results page will be generated at the following path inside the folder:
`automation/reports/report.html`

You can open that file in any web browser to see the results.
