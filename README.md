# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

The starter environment check should pass. The full test suite includes additional tests, and the two data-quality tests are expected to fail while the database contains the known violations. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```


## Week 3 Work

### SQL Data Quality
`sql/data-quality.sql` contains queries that check for invalid customer references, duplicate customer emails, invalid order quantities, negative product stock, and orders without items. It also includes a stretch query for comparing recorded order totals with calculated totals.

### Python Basics
The `python_basics/` folder contains practice scripts covering dictionaries, functions, and conditionals. It also includes a TypeScript-to-Python comparison note for the profile validator task.

### Python Profile Validator
`src/profile_validator.py` checks whether user notifications are enabled. It safely handles missing settings and missing notification values.

To run the Python scripts:

```bash
python python_basics/dictionaries.py
python python_basics/functions.py
python python_basics/conditionals.py
python src/profile_validator.py
```


## Automated Tests

Run all tests from the project root with:

```bash
pytest -v
```

Run a specific test file with:

```bash
pytest tests/test_pytest_basics.py -v
pytest tests/test_profile_validator.py -v
pytest tests/test_api.py -v
pytest tests/test_cart.py -v
pytest tests/test_shop_data.py -v
```

### Test File Coverage

| Test file | What it checks |
|---|---|
| `test_pytest_basics.py` | Basic assertions and parameterized testing. |
| `test_profile_validator.py` | Notification settings, including missing settings and missing notification values. |
| `test_api.py` | Products API response status, product count, and product data. |
| `test_cart.py` | Adding products to a cart, retrieving cart contents, and rejecting requests with missing quantity. |
| `test_shop_data.py` | Orders linked to existing customers and duplicate customer email addresses. |

### Fixtures

`tests/conftest.py` contains two pytest fixtures:

- `cart`: Creates a cart before a test and deletes it afterwards.
- `db`: Opens `data/shop.db` in read-only mode and closes the connection after a test.

### Expected Data Quality Failures

The two tests in `test_shop_data.py` are expected to fail with the current database because existing records violate the data rules:

- Three orders reference customers that do not exist.
- Two duplicate customer email groups exist.

These failures identify existing data-quality problems rather than errors in the test logic.

### Regression Tests and Experiments

Run the regression tests in `tests/` with `pytest`. Run today's experiments with `pytest experiments/`.
