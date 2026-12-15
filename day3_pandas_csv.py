import requests
import pandas as pd

rows = []

for post_id in range(1, 6):
    r = requests.get(f'https://jsonplaceholder.typicode.com/posts/{post_id}', timeout=10)
    data = r.json()
    rows.append({"id": data["id"], "title": data["title"]})
    
df = pd.DataFrame(rows)
# print(df)

print("total rows: ", df.shape[0], "total column: ", df.shape[1])

df.to_csv("posts.csv", index=False)

print("post.csv is saved")

