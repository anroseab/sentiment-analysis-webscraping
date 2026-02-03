ASPECT_KEYWORDS = {
    "Quality": [
        "quality", "build", "material", "durable", "finish",
        "premium", "cheap", "fragile", "sturdy"
    ],
    "Performance": [
        "performance", "speed", "slow", "lag", "smooth",
        "battery", "heating", "crash", "bug"
    ],
    "Price / Value": [
        "price", "cost", "expensive", "cheap",
        "overpriced", "value", "worth"
    ],
    "Appreciation": [
         "beautiful", "great work", "wonderful", "love", "happy", "thanks", "kudos", "good job", "awesome", "excellent"
    ],
    "Delivery": [
        "delivery", "shipping", "late", "delay",
        "arrived", "courier", "packaging"
    ],
    "Customer Service": [
        "service", "support", "refund", "return",
        "replacement", "customer care", "response"
    ],
    "User Experience": [
        "experience", "interface", "ui", "ux",
        "easy", "difficult", "confusing", "design"
    ],
    "Reliability": [
        "reliable", "trust", "scam", "fake",
        "authentic", "warranty", "guarantee"
    ],
    "Functionality": [
        "works", "feature", "setting", "mode", "broken", "glitch"
    ],
    "Account": [
        "login", "sign in", "account", "password", "email"
    ],
    "Updates": [
        "update", "version", "new"
    ]
}

def detect_multiple_aspects(text):
    t = text.lower()
    aspects = []

    for aspect, keywords in ASPECT_KEYWORDS.items():
        if any(k in t for k in keywords):
            aspects.append(aspect)

    return aspects if aspects else ["General"]
