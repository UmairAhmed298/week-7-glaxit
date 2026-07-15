from textblob import TextBlob


def predict_sentiment(text: str):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity  # ranges from -1 (negative) to 1 (positive)

    if polarity > 0:
        label = "POSITIVE"
    elif polarity < 0:
        label = "NEGATIVE"
    else:
        label = "NEUTRAL"

    return {
        "label": label,
        "confidence": round(abs(polarity), 4),
    }