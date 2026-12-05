# QA Bootcamp: Week 3

This project contains Python practice exercises, SQL data-quality checks and automated tests for an online hardware shop. The tests cover the shop API, database, returns-policy chatbot and customer-support agent.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop containing customers, products, orders and order items. |
| `sql/` | SQL queries for checking database quality. |
| `python_basics/` | Python practice scripts covering dictionaries, functions and conditionals. |
| `src/` | Code under test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Both are treated as black boxes and tested through their functions. |
| `tests/` | Automated pytest tests. |
| `experiments/` | Exploratory chatbot checks kept separate from the main test suite. |

## Requirements

- Python 3.9 or newer.
- Packages listed in `requirements.txt`.

Check your Python version:

```bash
python --version
```

## Setup

Create a virtual environment in the project folder:

```bash
python -m venv venv
```

Activate it.

**Windows:**

```powershell
venv\Scripts\activate
```

**Mac or Linux:**

```bash
source venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the tests

Run the complete test suite from the project root:

```bash
pytest
```

Show individual test results:

```bash
pytest -v
```

Show the reasons for expected failures:

```bash
pytest -rx
```

Run an individual test file:

```bash
pytest tests/test_setup.py -v
pytest tests/test_pytest_basics.py -v
pytest tests/test_profile_validator.py -v
pytest tests/test_api.py -v
pytest tests/test_cart.py -v
pytest tests/test_capstone_api.py -v
pytest tests/test_shop_data.py -v
pytest tests/test_agent.py -v
pytest tests/test_capstone_ai.py -v
```

Run the chatbot experiments separately:

```bash
pytest experiments/ -v
```

Because `pytest.ini` puts `src` on the Python path, tests can import the application functions directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Week 3 Work

### SQL Data Quality

`sql/data-quality.sql` contains queries that check for invalid customer references, duplicate customer emails, invalid order quantities, negative product stock and orders without items. It also includes a stretch query for comparing recorded order totals with calculated totals.

### Python Basics

The `python_basics/` folder contains practice scripts covering dictionaries, functions and conditionals. It also includes a TypeScript-to-Python comparison note for the profile validator task.

### Python Profile Validator

`src/profile_validator.py` checks whether user notifications are enabled. It safely handles missing settings and missing notification values.

Run the Python scripts:

```bash
python python_basics/dictionaries.py
python python_basics/functions.py
python python_basics/conditionals.py
python src/profile_validator.py
```

## Automated Tests

The project uses `pytest` to test the API, database, chatbot and customer-support agent. The tests check expected behaviour, validate data and identify known defects without changing the application code.

### Test File Coverage

| Test file | What it checks |
|---|---|
| `test_setup.py` | Checks the Python environment, database file and required database tables. |
| `test_pytest_basics.py` | Basic assertions, membership, length and parameterized tests. |
| `test_profile_validator.py` | Notification settings, including missing settings and missing notification values. |
| `test_api.py` | Products API response status, product count and product data. |
| `test_cart.py` | Adding products to a cart, retrieving cart contents and rejecting requests with missing quantity. |
| `test_capstone_api.py` | Cart API behaviour, including retrieving carts and validating invalid add-item requests. |
| `test_shop_data.py` | Database relationships and duplicate customer email addresses. |
| `test_agent.py` | Agent tool selection, tool arguments, order statuses and the number of tool calls. |
| `test_capstone_ai.py` | Chatbot policy answers and agent behaviour when handling order cancellation. |

### Shared Fixtures

`tests/conftest.py` contains two shared pytest fixtures:

- `cart`: Creates a cart before a test and deletes it afterwards.
- `db`: Opens `data/shop.db` in read-only mode and closes the connection after a test.

### Expected Failures

Some tests are marked as expected failures because they identify known defects in the current system.

**Agent behaviour**

- When asked to cancel delivered order `2002`, the agent makes an unexpected refund call instead of leaving the order unchanged.
- When asked for the status of pending order `1003`, the agent attempts to cancel the order instead of only checking its status.
- The refund argument test expects a numeric amount of `80.0`, but the observed tool call supplies the string `"80"`.

**Database data quality**

- Three orders reference customer IDs that do not exist: `1`, `24` and `48`.
- Two duplicate customer email groups exist: `faraji.bello@example.com` and `neema.achola@example.com`.

These tests remain in the suite and use `pytest.mark.xfail(strict=True)` with reasons explaining the observed behaviour or data-quality problem.

Using `strict=True` means pytest reports an unexpected pass as a failure if a test marked as an expected failure starts passing. This is useful because it alerts us that a known defect may have been fixed and that the test's expected-failure marker should be reviewed.

### Final Suite Verification

The final full-suite run was completed using:

```bash
pytest -rx
```

Results:

- 41 tests collected
- 29 passed
- 12 expected failures
- 0 unexpected failures

All known defects remain documented as expected failures. The test suite completed without unexpected failures.

### Regression Tests and Experiments

The main regression tests are kept in `tests/` and can be run from the project root with:

```bash
pytest
```

Exploratory chatbot checks are kept separately in `experiments/test_chatbot_rules.py`. Run them independently with:

```bash
pytest experiments/ -v
```