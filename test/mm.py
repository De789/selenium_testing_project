import requests

url = "https://jsonplaceholder.typicode.com/posts"
payload = {"title": "foo", "body": "bar", "userId": 1}

response = requests.post(url, json=payload)

print(response.status_code)  # 201
print(response.json())
