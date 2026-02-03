from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="nlptown/bert-base-multilingual-uncased-sentiment",
    return_all_scores=True
)

def predict_sentiment_with_confidence(text):
    if not isinstance(text, str):
        print(f"Invalid text type: {type(text)}, value: {repr(text)}")
        return "Neutral", 3, 0.0
    
    if not text.strip():
        return "Neutral", 3, 0.0
    
    try:
        result = classifier(text[:512])
        if not isinstance(result, list) or not result:
            return "Neutral", 3, 0.0
        
        # Fix parsing: result can be [dict] or [[dict, dict, ...]]
        first_item = result[0]
        
        if isinstance(first_item, list):
            # It's a list of scores, find the best one
            best = max(first_item, key=lambda x: x["score"])
        elif isinstance(first_item, dict):
            # It's already the best score (or unique result)
            best = first_item
        else:
            return "Neutral", 3, 0.0
            
        label = best["label"]
        confidence = round(best["score"] * 100, 2)

        if label in ["1 star", "2 stars"]:
            sentiment = "Negative"
            score = 1
        elif label == "3 stars":
            # Heuristic: Check for strong positive words to override "Neutral"
            positive_keywords = ["love", "great", "excellent", "amazing", "beautiful", "best", "wonderful", "happy"]
            if any(word in text.lower() for word in positive_keywords):
                 sentiment = "Positive"
                 score = 4 # Boost score
            else:
                sentiment = "Neutral"
                score = 3
        else:
            sentiment = "Positive"
            score = 5

        return sentiment, score, confidence
    except Exception as e:
        print(f"Error in sentiment analysis: {e}")
        return "Neutral", 3, 0.0
