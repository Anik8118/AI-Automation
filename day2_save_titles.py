import requests

titles = []

for post_id in range(1, 6):
    r = requests.get(f'https://jsonplaceholder.typicode.com/posts/{post_id}', timeout = 10)
    data = r.json()
    titles.append(data["title"])

with open("titles.txt", "w", encoding="utf-8") as f:
    for t in titles:
        f.write(t + "\n")

print("Total Saved: ", len(titles), "titles")