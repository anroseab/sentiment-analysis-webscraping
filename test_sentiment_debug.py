from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="nlptown/bert-base-multilingual-uncased-sentiment",
    return_all_scores=True
)

texts = [
    "Beautiful work and great idea.",
    "I love when these pop up. It reminds me that we really have had a wonderful life.",
    "So happy to be able to look back over the years its positive right? it shows that neutral"
]

for text in texts:
    print(f"Processing: {text}")
    result = classifier(text[:512])
    print(f"DEBUG: raw result type: {type(result)}")
    print(f"DEBUG: raw result: {result}")
    
    # Attempting to mimic app.py logic to see what happens
    if isinstance(result, list) and result:
        scores = result[0]
        if isinstance(scores, list):
            best = max(scores, key=lambda x: x["score"])
            print(f"Best Label: {best['label']}, Score: {best['score']:.4f}")
    
    print("-" * 20)
