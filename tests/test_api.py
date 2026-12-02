import requests


def test_products_api():
    url = "https://api.practicesoftwaretesting.com/products"

    response = requests.get(url, timeout=10)

    # Check the HTTP response
    assert response.status_code == 200

    # Check the total number of products
    data = response.json()
    total = data["total"]

    assert isinstance(total, (int, float))
    assert total > 0

    # Check the first product has a name and a price
    products = data["data"]

    assert len(products) > 0

    first_product = products[0]

    assert isinstance(first_product.get("name"), str)
    assert first_product["name"].strip() != ""
    assert "price" in first_product
    assert first_product["price"] is not None