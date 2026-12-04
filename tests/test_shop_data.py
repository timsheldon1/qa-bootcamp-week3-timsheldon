
import pytest


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known database defect: SQL check found 3 orders "
        "(IDs 1, 24 and 48) referencing non-existent customer IDs."
    ),
)
def test_every_order_has_a_customer(db):
    query = """
        SELECT o.*
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE c.id IS NULL;
    """

    cursor = db.execute(query)
    violations = cursor.fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} orders linked to non-existent customers"
    )


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known database defect: SQL check found duplicate email groups "
        "for faraji.bello@example.com and neema.achola@example.com."
    ),
)
def test_no_duplicate_customer_emails(db):
    query = """
        SELECT email, COUNT(*) AS duplicate_count
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1;
    """

    cursor = db.execute(query)
    violations = cursor.fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} duplicate customer email groups"
    )
