import requests

url = "http://127.0.0.1:5000/analyze"
data = {"url": "https://www.trustpilot.com/review/www.example.com"} # This won't trigger the new logic directly unless we mock reviews logic or use a real URL
# But we can assume the user will test manually. 
# Let's just create a quick test script that imports the functions directly to verify logic without server restart if possible,
# or just rely on manual verification.

# Actually, let's just make a script that imports the model/aspect functions and runs them on the user's strings.
# This avoids the server restart issue for verification.

from sentiment.model import predict_sentiment_with_confidence
from sentiment.aspects import detect_multiple_aspects

texts = [
    "Beautiful work and great idea.",
    "I love when these pop up. It reminds me that we really have had a wonderful life.",
    "So happy to be able to look back over the years its positive right? it shows that neutral"
]

print("Verifying Logic Changes:")
for text in texts:
    print(f"Text: {text}")
    sentiment, score, conf = predict_sentiment_with_confidence(text)
    aspects = detect_multiple_aspects(text)
    print(f"  Sentiment: {sentiment} (Score: {score})")
    print(f"  Aspects: {aspects}")
    print("-" * 20)

