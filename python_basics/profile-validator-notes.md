# TypeScript-to-Python Comparison: Profile Validator

### 1. Profile Shape
In TypeScript, the `UserProfile` type defines the structure of a user with an ID, username and optional settings containing optional notifications. In Python, I will represent the same structure using dictionaries with key-value pairs.

### 2. Test Users
The original TypeScript implementation contains four users: Alice, Bob, Charlie and Dana. For the Python version, I will use the three required test cases:
- Alice has notifications set to `True`.
- Bob has no `settings` property.
- Charlie has `settings`, but no `notifications` property.

### 3. The isNotified Function
The TypeScript function uses optional chaining (`?.`) and nullish coalescing (`??`) to safely retrieve the notification value. In Python, I will recreate this using a function named `is_notified(user)` and dictionary `.get()` methods.

### 4. Handling Missing Data
In TypeScript, missing settings or notifications result in `false`. In Python, I will use `.get()` to safely access dictionary values and return `False` when either key is missing. Python represents an absent value using `None`, which is different from the boolean value `False`.