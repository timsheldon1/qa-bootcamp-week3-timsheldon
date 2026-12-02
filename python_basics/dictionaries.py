
# Python dictionaries store data as key-value pairs.

user = {
    "name": "Tim",
    "role": "QA Engineer",
    "language": "Python",
    "active": True
}

# Access dictionary values
print(user["name"])
print(user["role"])

# Use get() to safely access a key
print(user.get("email", "Email not provided"))

# Add a new key
user["email"] = "tim@example.com"

# Update an existing value
user["role"] = "Software Tester"

print(user)
