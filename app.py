import requests
import random

BASE_URL = "https://jsonplaceholder.typicode.com/posts"

def get_random_post():
    post_id = random.randint(1, 100)
    print(f"[INFO] Згенеровано випадковий id: {post_id}")

    url = f"{BASE_URL}/{post_id}"
    print(f"[INFO] Виконується запит: {url}")

    try:
        response = requests.get(url)

        if response.status_code != 200:
            print(f"[ERROR] Запит завершився з кодом {response.status_code}")
            return

        data = response.json()

        print("\n=== Результат ===")
        print(f"ID   : {data['id']}")
        print(f"Title: {data['title']}")
        print(f"Body : {data['body']}")

    except Exception as e:
        print(f"[ERROR] {e}")

get_random_post()
