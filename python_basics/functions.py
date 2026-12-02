
# A simple function
def greet(name):
    return f"Hello, {name}!"


# A function with a default parameter
def calculate_total(price, quantity=1):
    return price * quantity


# A function that handles missing data
def get_user_email(user):
    return user.get("email", "Email not provided")


# Call the functions
print(greet("Tim"))
print(calculate_total(100, 3))
print(calculate_total(100))
print(get_user_email({"name": "Tim"}))
