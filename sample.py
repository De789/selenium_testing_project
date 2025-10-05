import requests

# Step 1: Authenticate
auth_res = requests.post(
    "https://example.com/api/auth", json={"user": "mahesh", "pwd": "123"}
)
token = auth_res.json()["token"]

# Step 2: Use token to fetch profile
profile_res = requests.get(
    "https://example.com/api/profile", headers={"Authorization": f"Bearer {token}"}
)
user_id = profile_res.json()["id"]

# Step 3: Use user_id to fetch orders
orders_res = requests.get(
    f"https://example.com/api/orders/{user_id}",
    headers={"Authorization": f"Bearer {token}"},
)

print(orders_res.json())
