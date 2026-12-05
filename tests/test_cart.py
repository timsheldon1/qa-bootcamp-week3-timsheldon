
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"

PRODUCT_ID = "01M90WHYQFY2D7Y586QYQTZN52"

def test_adding_product_to_cart(cart):
    print(f"Cart ID: {cart}")

    # Add the product with quantity 2
    add_response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": PRODUCT_ID,
            "quantity": 2,
        },
        headers={
            "Accept": "application/json",
        },
        timeout=10,
    )

    print("Add response status:", add_response.status_code)
    print("Add response body:", add_response.text)

    assert add_response.status_code == 200

    # Retrieve the cart and verify the product was added
    get_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10,
    )

    assert get_response.status_code == 200

    cart_data = get_response.json()
    cart_items = cart_data["cart_items"]

    matching_items = [
        item for item in cart_items
        if item["product_id"] == PRODUCT_ID
    ]

    assert len(matching_items) > 0
    assert matching_items[0]["quantity"] == 2


def test_missing_quantity_is_rejected(cart):
    print(f"Cart ID: {cart}")

    # Confirm the cart exists before testing
    check_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10,
    )

    print("Cart check status:", check_response.status_code)
    print("Cart check body:", check_response.text)

    assert check_response.status_code == 200

    # Send request without quantity
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": PRODUCT_ID,
        },
        headers={
            "Accept": "application/json",
        },
        timeout=10,
    )

    print("Response status:", response.status_code)
    print("Response body:", response.text)

    assert response.status_code == 422

    errors = response.json().get("errors", {})
    assert "quantity" in errors
    assert "The quantity field is required." in errors["quantity"]
