import requests

url = "https://api.practicesoftwaretesting.com/products"

response = requests.get(url, timeout=10)

print("Status code:", response.status_code)

data = response.json()

print("Total products:", data["total"])