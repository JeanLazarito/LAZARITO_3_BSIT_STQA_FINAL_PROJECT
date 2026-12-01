# SauceDemo Automation Testing Project

## 1. Project Description

An automated software testing project for the SauceDemo
e-commerce web application using Python, Selenium WebDriver,
and Pytest.

## 2. Project Objectives

- Automate testing of the SauceDemo application.
- Verify application functionality and usability.
- Perform positive, negative, and regression testing.
- Identify and document application defects.
- Generate automated testing reports.

## 3. Technologies Used

- Python
- Selenium WebDriver
- Pytest
- pytest-html
- Google Chrome
- PyCharm
- Git and GitHub

## 4. Prerequisites

- Python 3.x
- Google Chrome
- PyCharm
- pip

## 5. Installation

Install the required dependencies:

    pip install -r requirements.txt

## 6. Running the Tests

Run all test cases:

    pytest -v

Run a specific test file:

    pytest tests/test_login.py

Run tests with detailed results:

    pytest -v -ra

## 7. Generating HTML Reports

    pytest --html=reports/test_report.html --self-contained-html

Open reports/test_report.html in a browser to view the results.

## 8. Project Structure

- config/ - Application configuration
- pages/ - Page Object Model classes
- tests/ - Automated test scripts
- reports/ - Generated HTML reports
- screenshots/ - Test screenshots
- utilities/ - Reusable helper functions

## 9. Test Documentation

Test cases, execution results, screenshots, and
bug reports are stored in their respective folders.