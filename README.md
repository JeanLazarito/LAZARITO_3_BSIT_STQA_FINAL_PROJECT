# SauceDemo Automation Testing Project

## 1. Project Description

This project is an automated testing framework for the SauceDemo e-commerce web application. It uses Python, Selenium WebDriver, and Pytest to test application functionality through a web browser.

The framework follows the Page Object Model (POM) design pattern to separate page-specific locators and actions from test cases.

**Target application:** https://www.saucedemo.com/

**Project status:** In progress. Login, authentication, and navigation/shared component tests (`ShoppingCart`, `Footer`, `SideMenu`) have been implemented. The remaining application modules (`inventory`, `cart`, `checkout`, `order`/`complete`, and `logout`) are currently stubbed and will be added as development continues.

## 2. Project Objectives

- Automate functional and user-interface tests for SauceDemo.
- Verify successful and unsuccessful login scenarios.
- Use reusable page classes and helper functions.
- Apply Pytest fixtures, parametrization, and assertions.
- Use explicit waits for reliable browser interactions.
- Capture screenshots as test evidence where configured.
- Generate HTML test execution reports.
- Expand test coverage to the inventory, cart, checkout, order completion, and logout modules.

## 3. Technologies and Tools

- **Python 3.x** – programming language
- **Selenium WebDriver** – browser automation
- **Pytest** – testing framework
- **pytest-html** – HTML test reports
- **pytest-xdist** – optional parallel test execution
- **pytest-rerunfailures** – optional rerunning of failed tests
- **Google Chrome** – browser under test
- **Visual Studio Code (VS Code)** – development environment
- **Git and GitHub** – version control and source-code hosting

## 4. Prerequisites

Before setting up the project, install:

- Python 3.x
- Google Chrome
- Visual Studio Code
- The Python extension for VS Code
- pip (Python package installer)

## 5. Project Structure

The project is organized as follows:

```text
SauceDemo_Automation_Project/
|
|-- config/
|   `-- config.py
|
|-- pages/
|   |-- components/
|   |   |-- footer.py
|   |   |-- shopping_cart.py
|   |   `-- side_menu.py
|   |-- base_page.py
|   |-- cart_page.py         # Stub (in progress)
|   |-- checkout_page.py     # Stub (in progress)
|   |-- complete_page.py     # Stub (in progress)
|   |-- inventory_page.py
|   |-- login_page.py
|   `-- overview_page.py     # Stub (in progress)
|
|-- tests/
|   |-- test_cart.py         # Stub (in progress)
|   |-- test_checkout.py     # Stub (in progress)
|   |-- test_complete.py     # Stub (in progress)
|   |-- test_inventory.py    # Stub (in progress)
|   |-- test_login.py
|   |-- test_logout.py       # Stub (in progress)
|   |-- test_navigation.py
|   `-- test_order.py        # Stub (in progress)
|
|-- utilities/
|   |-- helpers.py
|   `-- screenshot.py
|
|-- reports/                 # Generated HTML test reports
|-- screenshots/             # Failure screenshot evidence
|
|-- conftest.py              # Shared Pytest fixtures and hooks
|-- pytest.ini               # Pytest configuration
|-- requirements.txt         # Project dependencies
|-- README.md                # Project documentation
`-- .gitignore               # Files and folders excluded from Git
```

The stubbed page and test files will be populated as the remaining modules are implemented.

## 6. Setup in Visual Studio Code

1. Open VS Code.
2. Select **File > Open Folder** and open the project root folder.
3. Open the integrated terminal using **Terminal > New Terminal**.
4. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

5. Activate the virtual environment in PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

6. Install the project dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

7. In VS Code, open the Command Palette with `Ctrl + Shift + P`, select **Python: Select Interpreter**, and choose the interpreter inside `.venv` (usually `.venv\Scripts\python.exe`).

If the virtual environment already exists, you can activate it and install the dependencies without creating it again.

## 7. Running the Tests

Run all currently available tests:

```bash
pytest
```

Run only a specific test module (e.g., login or navigation tests):

```bash
pytest tests/test_login.py
pytest tests/test_navigation.py
```

Show a detailed test summary, including extra report information:

```bash
pytest -v -ra
```

Run tests with a half-second demonstration pause after supported browser actions:

```bash
pytest --slow 0.5
```

The `--slow` option is intended for demonstrations. By default, the framework does not add these demonstration pauses.

## 8. HTML Test Reports

The project is configured to generate a self-contained HTML report. When tests are run without a manually specified report path, `conftest.py` assigns a report filename in the `reports/` folder using the test file name (or `all` when running the full test suite) and a timestamp.

To specify a report filename manually, run:

```bash
pytest --html=reports/test_report.html
```

Make sure the `reports/` folder exists before running the tests. After execution, open the generated `.html` file in a web browser to view the report.

## 9. Screenshots

The project includes unique screenshot filename generation in `utilities/screenshot.py`. When a test fails during the `setup` or `call` phase and uses the `driver` fixture, the `pytest_runtest_makereport` hook in `conftest.py` automatically captures a screenshot and saves it under `screenshots/<module>/` (for example, `screenshots/login/` or `screenshots/navigation/`).

## 10. Current Test Coverage

The **login module** (`tests/test_login.py`) currently contains 14 test cases (`TC-LOGIN-001` to `TC-LOGIN-014`):

- Login with valid credentials
- Login with an invalid username, invalid password, empty username, empty password, both fields empty, and locked-out account (parametrized)
- Closing the login error message
- Password field masking
- Login with special SauceDemo accounts (`problem_user`, `performance_glitch_user`, `error_user`, `visual_user`) (parametrized)
- Browser back and forward navigation after login

The **navigation and shared components module** (`tests/test_navigation.py`) currently contains test coverage (`TC-NAV-001` to `TC-NAV-022`) for:

- Shopping cart icon visibility, clickability, navigation, empty-badge state, and item count badge
- Footer visibility, copyright text, and social links (X, Facebook, LinkedIn)
- Side menu open/close, menu link visibility/clickability, `All Items`, `About`, `Reset App State`, `Dynamic Catalog` submenu links, cart-page menu availability, and state after page refresh

Additional test cases are planned for the remaining modules (currently empty stubs):

- Product inventory (`tests/test_inventory.py`)
- Shopping cart (`tests/test_cart.py`)
- Checkout information and overview (`tests/test_checkout.py`)
- Order completion (`tests/test_order.py`)
- Logout and access control after logout (`tests/test_logout.py`)

The project brief specifies a target of at least 50 automated test cases. The test suite currently has 36 implemented test cases and is being expanded toward the required coverage.

## 11. Configuration

Application URLs, test account credentials, and the Selenium wait timeout are stored in `config/config.py` so they can be reused by page classes and tests.

Pytest settings, including test discovery patterns and default command-line options, are stored in `pytest.ini`. Shared browser and page fixtures are defined in `conftest.py`.

## 12. Test Documentation and Deliverables

As the project progresses, the documentation and deliverables will include test cases, execution reports, screenshot evidence, and defect reports. These should reflect actual test execution results and verified application behavior.