"""Sentiment analysis.

Primary path in the lab is IBM Watson NLU. Without an IBM Cloud account
that endpoint is unreachable, so a transparent local fallback scores the
text with a small lexicon. The response shape matches Watson:
{"sentiment": "positive"|"negative"|"neutral", "score": float}
"""

POSITIVE = {
    "fantastic",
    "great",
    "excellent",
    "amazing",
    "good",
    "love",
    "best",
    "wonderful",
    "happy",
    "perfect",
    "awesome",
    "outstanding",
}
NEGATIVE = {
    "bad",
    "terrible",
    "awful",
    "poor",
    "worst",
    "hate",
    "horrible",
    "disappointed",
}


def analyze_review_sentiments(text):
    words = {w.strip(".,!").lower() for w in text.split()}
    pos = len(words & POSITIVE)
    neg = len(words & NEGATIVE)
    if pos > neg:
        return {"sentiment": "positive", "score": round(0.5 + 0.1 * pos, 2)}
    if neg > pos:
        return {"sentiment": "negative", "score": round(-0.5 - 0.1 * neg, 2)}
    return {"sentiment": "neutral", "score": 0.0}
