# Playwright Python Automation Framework

## Overview
This project is a UI automation framework developed using Playwright with Python and Pytest.

## Tech Stack
- Python
- Playwright
- Pytest
- Page Object Model (POM)
- Git & GitHub
- HTML Reporting
- Logging Framework

## Framework Structure

PlaywrightPython
|
├── pages
│   └── login_page.py
|
├── tests
│   └── test_login.py
|
├── utils
│   └── logger.py
|
├── conftest.py
├── pytest.ini
├── requirements.txt


## Test Scenarios Covered

- Valid Login
- Invalid Login
- Empty Username Validation
- Locked User Validation
- Multiple User Login Scenarios


## Execution

Install dependencies:

pip install -r requirements.txt


Run Tests:

pytest -v


Generate HTML Report:

pytest --html=report.html


## Reporting

Framework generates:
- Execution logs
- HTML test reports
- Screenshots on failure


## Author

Mohammad Tariqu
QA Engineer | Automation Tester
