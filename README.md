# Living Documentation Framework

A BDD framework where plain English test scenarios drive executable code and automatically generate human-readable HTML documentation. Built with Python Behave.

The idea is that the `.feature` files ARE the documentation — they describe what the system does in plain English, and they also run as tests. So documentation can never go out of date because it's generated from the same code that verifies behavior.

---

## Domain: User Authentication System

Three feature areas covered:
- User Login (4 scenarios)
- User Registration (4 scenarios)
- Password Management (3 scenarios)

11 scenarios, 54 steps — all passing.

---

## Project structure

```
living-docs/
├── features/
│   ├── user_login.feature          plain English login scenarios
│   ├── user_registration.feature   plain English registration scenarios
│   ├── password_management.feature plain English password scenarios
│   ├── environment.py              behave setup hooks
│   └── steps/
│       ├── auth_app.py             actual application logic
│       └── steps.py                links Gherkin steps to Python code
├── reports/
│   └── living_documentation.html  generated HTML report
├── behave.ini
└── requirements.txt
```

---

## How living documentation works

1. You write `.feature` files in plain English (Gherkin syntax)
2. Step definitions in `steps.py` link each sentence to real Python code
3. Behave runs all scenarios and generates an HTML report
4. The report IS your documentation — generated directly from code

Example feature file:
```gherkin
Scenario: Successful login with valid credentials
  Given a user exists with email "ashok@example.com" and password "secure123"
  When they attempt to login with email "ashok@example.com" and password "secure123"
  Then the login should succeed
  And they should receive an access token
```

This reads like a spec document and runs as a test at the same time.

---

## Setup and run

```bash
pip install -r requirements.txt
behave
```

To regenerate the HTML report:
```bash
behave -f behave_html_formatter:HTMLFormatter -o reports/living_documentation.html
```

---

## View the documentation report

The generated report is hosted at:
**https://Ashok-1107.github.io/living-docs/reports/living_documentation.html**

Or open `reports/living_documentation.html` locally in any browser.

---

## Why this matters

In most projects, documentation gets written once and goes stale. With living documentation, every time you run `behave`, the report regenerates from the actual test code. If a scenario fails, the report shows it — so you always know what the system actually does, not what someone wrote it does six months ago.

---

*Ashok Sravan Gajjala — June 2026*
