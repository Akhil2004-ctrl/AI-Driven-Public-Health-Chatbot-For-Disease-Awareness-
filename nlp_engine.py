from langdetect import detect

def detect_language(text):
    try:
        return "te" if detect(text) == "te" else "en"
    except:
        return "en"

def detect_intent(text):
    text = text.lower()

    if any(w in text for w in ["hi", "hello", "hey"]):
        return "greeting"

    if any(w in text for w in ["cold", "fever", "cough", "pain", "headache"]):
        return "symptom"

    if any(w in text for w in ["prevent", "care", "avoid"]):
        return "prevention"

    if any(w in text for w in ["risk", "danger", "serious"]):
        return "risk"

    return "general"
