
# Profile validator: safely handle missing notification settings.

test_users = [
    {
        "id": 1,
        "username": "alice",
        "settings": {
            "notifications": True,
        },
    },
    {
        "id": 2,
        "username": "bob",
    },
    {
        "id": 3,
        "username": "charlie",
        "settings": {},
    },
]


def is_notified(user):
    settings = user.get("settings")

    if settings is None:
        return False

    notifications = settings.get("notifications")

    if notifications is None:
        return False

    return notifications


for user in test_users:
    print(f"User {user['id']} ({user['username']}):", is_notified(user))
