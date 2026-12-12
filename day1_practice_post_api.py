import requests

r = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)

print("Status Code: ", r.status_code)

data = r.json()

print("Title: ", data["title"])

print("Body: ", data["body"])


#incorrect url

bad = requests.get("https://jsonplaceholder.typicode.com/posts/99999", timeout=10)

print("Status Code: ", bad.status_code)