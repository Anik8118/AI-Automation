import requests

for post_id in range(1, 6):

    r = requests.get(f'https://jsonplaceholder.typicode.com/posts/{post_id}', timeout=10)
    data = r.json()
    print(post_id, "-", r.status_code, "-", data["title"])
    