import requests
from bs4 import BeautifulSoup

SCRAPER_API_KEY = "e96273c7deae032cb956fc5cae9300e2"

def get_trustpilot_reviews(url, limit=20):
    r = requests.get(
        "http://api.scraperapi.com",
        params={"api_key": SCRAPER_API_KEY, "url": url},
        timeout=60
    )

    soup = BeautifulSoup(r.text, "lxml")
    reviews = soup.select("p[data-service-review-text-typography]")
    review_texts = []
    for rev in reviews[:limit]:
        text = rev.get_text().strip()
        if text:
            review_texts.append(text)
    return review_texts
