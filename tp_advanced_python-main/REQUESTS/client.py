import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_posts():
    try:
        response = requests.get(BASE_URL, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print("HTTP Error:", e)
        return None


if __name__ == "__main__":
    posts = fetch_posts()
    if posts:
        print("First 3 posts:")
        for post in posts[:3]:
            print(post)