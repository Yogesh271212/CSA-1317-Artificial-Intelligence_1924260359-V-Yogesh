# P34: Sentiment Analysis using Natural Language Processing (NLP) Techniques

import re

# Simple sentiment lexicons
POSITIVE_WORDS = {
    "good", "great", "excellent", "amazing", "wonderful", "happy",
    "love", "best", "fantastic", "awesome", "nice", "enjoyed", "positive"
}

NEGATIVE_WORDS = {
    "bad", "terrible", "awful", "horrible", "worst", "hate",
    "poor", "disappointed", "sad", "boring", "negative", "slow", "broken"
}

STOPWORDS = {"the", "is", "was", "a", "an", "and", "or", "to", "of", "in", "it", "this", "that"}


def preprocess(text):
    # Lowercase and extract alphabetic tokens
    tokens = re.findall(r"[a-z]+", text.lower())
    # Remove stopwords
    return [word for word in tokens if word not in STOPWORDS]


def analyze_sentiment(text):
    tokens = preprocess(text)
    pos_score = sum(1 for word in tokens if word in POSITIVE_WORDS)
    neg_score = sum(1 for word in tokens if word in NEGATIVE_WORDS)
    score = pos_score - neg_score

    if score > 0:
        label = "Positive"
    elif score < 0:
        label = "Negative"
    else:
        label = "Neutral"

    return label, score


if __name__ == "__main__":
    sample_reviews = [
        "This product is amazing and works great!",
        "Terrible experience, the service was slow and awful.",
        "The package arrived on Tuesday."
    ]

    for review in sample_reviews:
        sentiment, score = analyze_sentiment(review)
        print(f"Text: \"{review}\"")
        print(f"Sentiment: {sentiment} (Score: {score})\n")
