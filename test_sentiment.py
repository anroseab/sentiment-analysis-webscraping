from sentiment.model import predict_sentiment_with_confidence

# Test with a sample text
text = "This is a great product!"
try:
    result = predict_sentiment_with_confidence(text)
    print("Result:", result)
except Exception as e:
    print("Error:", e)
    import traceback
    traceback.print_exc()