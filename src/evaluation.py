import json
import re
from collections import Counter

def normalize_text(text):
    return re.sub(r"\s+", " ", str(text).strip())

def exact_consistency(outputs):
    cleaned = [normalize_text(x) for x in outputs if isinstance(x, str)]
    if not cleaned:
        return 0.0
    most_common_count = Counter(cleaned).most_common(1)[0][1]
    return round((most_common_count / len(cleaned)) * 100, 2)

def valid_sentiment_label(text):
    return normalize_text(text) in {"Positive", "Negative", "Neutral"}

def valid_product_format(text):
    return all(label in text for label in ["Headline:", "Description:", "CTA:"])

def valid_json(text):
    try:
        json.loads(text)
        return True
    except Exception:
        return False
