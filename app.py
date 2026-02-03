from flask import Flask, render_template, request, redirect, url_for
from scraper.trustpilot import get_trustpilot_reviews
from scraper.apple_store import get_apple_store_reviews
from sentiment.model import predict_sentiment_with_confidence
from sentiment.aspects import detect_multiple_aspects
from collections import Counter

app = Flask(__name__)

# TEMP storage (fine for project/demo)
GLOBAL_RESULTS = {}

def process_url(url):
    """Helper to process a single URL and return analysis data."""
    if not url:
        return None

    if "trustpilot.com" in url:
        reviews = get_trustpilot_reviews(url)
        platform = "Trustpilot"
    elif "apps.apple.com" in url:
        app_id = url.split("/id")[-1]
        reviews = get_apple_store_reviews(app_id)
        platform = "Apple App Store"
    else:
        return {"error": "Unsupported platform"}

    results = []
    scores = []
    aspect_counter = Counter()

    for r in reviews:
        if not isinstance(r, str):
            continue
            
        sentiment, score, confidence = predict_sentiment_with_confidence(r)
        aspects = detect_multiple_aspects(r)

        scores.append(score)

        for a in aspects:
            aspect_counter[a] += 1
            results.append({
                "text": r,
                "aspect": a,
                "sentiment": sentiment,
                "confidence": confidence
            })

    overall_score = round(sum(scores) / len(scores), 2) if scores else 0
    
    return {
        "platform": platform,
        "overall_score": overall_score,
        "aspect_counts": dict(aspect_counter),
        "reviews": results,
        "url": url
    }

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    # Check for single URL mode
    single_url = request.form.get("url")
    
    if single_url:
        data = process_url(single_url)
        if not data or "error" in data:
             return f"Error: {data.get('error') if data else 'Invalid URL'}"
        
        GLOBAL_RESULTS["p1"] = data["reviews"]
        return render_template(
            "result.html",
            platform=data["platform"],
            overall_score=data["overall_score"],
            aspect_counts=data["aspect_counts"]
        )

    # Comparison mode
    url1 = request.form.get("url1")
    url2 = request.form.get("url2")

    data1 = process_url(url1)
    data2 = process_url(url2)
    
    if not data1 or "error" in data1:
        error_msg = data1.get('error') if data1 else 'Empty URL 1'
        return f"Error with URL 1: {error_msg}"
    if not data2 or "error" in data2:
        error_msg = data2.get('error') if data2 else 'Empty URL 2'
        return f"Error with URL 2: {error_msg}"

    # Store results globally
    GLOBAL_RESULTS["p1"] = data1["reviews"]
    GLOBAL_RESULTS["p2"] = data2["reviews"]

    # Determine winner
    if data1["overall_score"] > data2["overall_score"]:
        winner = "Product 1"
    elif data2["overall_score"] > data1["overall_score"]:
        winner = "Product 2"
    else:
        winner = "Tie"

    return render_template(
        "comparison.html",
        p1=data1,
        p2=data2,
        winner=winner
    )

@app.route("/reviews")
def reviews_page():
    product_id = request.args.get("p", "p1") 
    reviews = GLOBAL_RESULTS.get(product_id, [])
    return render_template(
        "reviews.html",
        results=reviews
    )

if __name__ == "__main__":
    app.run(debug=True)
