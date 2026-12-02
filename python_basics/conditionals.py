
# Conditionals allow a program to make decisions.

score = 75

if score >= 80:
    print("Grade: A")
elif score >= 70:
    print("Grade: B")
elif score >= 60:
    print("Grade: C")
else:
    print("Grade: F")


# Check whether a user account is active
user = {
    "name": "Tim",
    "active": True
}

if user.get("active") is True:
    print("Account is active")
else:
    print("Account is inactive")


# Handle missing data using None
email = None

if email is None:
    print("Email is missing")
else:
    print(email)
