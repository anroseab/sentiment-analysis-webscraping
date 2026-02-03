import requests

def get_apple_store_reviews(app_id, limit=20):
    url = f"https://itunes.apple.com/us/rss/customerreviews/id={app_id}/json"
    r = requests.get(url, timeout=30)

    data = r.json()
    entries = data["feed"]["entry"][1:]

    review_texts = []
    for e in entries[:limit]:
        text = e["content"]["label"]
        if isinstance(text, str) and text.strip():
            review_texts.append(text.strip())
    return review_texts
