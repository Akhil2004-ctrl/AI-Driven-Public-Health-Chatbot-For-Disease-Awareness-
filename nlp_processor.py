from langdetect import detect

def detect_language(text):
    try:
        lang = detect(text)
        return "te" if lang == "te" else "en"
    except:
        return "en"
