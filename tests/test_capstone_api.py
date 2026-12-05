
import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"

PRODUCT_ID = "01M8VDEY8ZHCZX99GZ97RA9Q5T"


def test_capstone_retrieve_existing_cart(cart):
    """An existing cart should be retrievable using its cart ID."""

    response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10,
    )

    assert response.status_code == 200

    cart_data = response.json()

    assert isinstance(cart_data["id"], str)
    assert cart_data["id"] == cart


def test_capstone_retrieve_nonexistent_cart():
    """A cart that does not exist should return HTTP 404."""

    nonexistent_cart_id = "capstone-nonexistent-cart-00000000"

    response = requests.get(
        f"{BASE_URL}/carts/{nonexistent_cart_id}",
        timeout=10,
    )

    assert response.status_code == 404
    assert response.json()["message"] == "Requested item not found"



@pytest.mark.parametrize(
    "payload",
    [
        pytest.param(
            {"quantity": 1},
            id="missing-product-id",
        ),
        pytest.param(
            {"product_id": PRODUCT_ID},
            id="missing-quantity",
        ),
        pytest.param(
            {"product_id": PRODUCT_ID, "quantity": "1"},
            id="quantity-is-string",
        ),
    ],
)
def test_capstone_reject_invalid_add_item_requests(cart, payload):
    """Invalid add-item request bodies should return HTTP 422."""

    check_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10,
    )

    print("Cart ID:", cart)
    print("Cart check:", check_response.status_code)
    print("Payload:", payload)

    response = requests.post(
    f"{BASE_URL}/carts/{cart}",
    json=payload,
    headers={"Accept": "application/json"},
    timeout=10,
)

    print("POST status:", response.status_code)
    print("POST response:", response.text)

    assert check_response.status_code == 200
    assert response.status_code == 422
