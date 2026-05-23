def detect_intent(text):
    text = text.lower()

    if any(word in text for word in ["hi", "hello", "hey"]):
        return "greeting"

    if any(word in text for word in ["cold", "fever", "pain", "symptom"]):
        return "symptom_analysis"

    if any(word in text for word in ["prevention", "care", "avoid"]):
        return "prevention"

    if any(word in text for word in ["risk", "danger"]):
        return "risk"

    return "general"
