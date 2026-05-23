def reason(symptoms, visual_hint=None):
    """
    Advanced symptom + visual based health awareness engine
    Includes emergency alert & medicine suggestions
    """

    # Normalize symptoms
    symptoms = [s.lower() for s in symptoms]

    # 🔹 Auto-append symptoms from camera
    if visual_hint == "fatigue":
        symptoms.extend(["fatigue", "weakness"])

    if visual_hint == "eye_irritation":
        symptoms.extend(["cold", "allergy"])

    if visual_hint == "no_person":
        return {
            "disease": "No Person Detected",
            "risk": "Low",
            "risk_te": "తక్కువ",
            "confidence": 0,
            "emergency": False,
            "reasons": ["Face not detected in camera"],
            "advice": "Please face the camera clearly and try again.",
            "advice_te": "దయచేసి మీ ముఖం కెమెరాకు స్పష్టంగా కనిపించేలా చూడండి.",
            "medicines": []
        }

    # 🔹 Disease knowledge base
    diseases = [
        {
            "name": "Common Cold / Allergy",
            "match": ["cold", "cough", "sneezing", "runny", "allergy"],
            "risk": "Low",
            "risk_te": "తక్కువ",
            "emergency": False,
            "advice": "Drink warm fluids, rest well, and avoid cold exposure.",
            "advice_te": "వెచ్చని ద్రవాలు త్రాగండి, విశ్రాంతి తీసుకోండి, చలికి దూరంగా ఉండండి.",
            "medicines": ["Paracetamol", "Antihistamine", "Steam inhalation"]
        },
        {
            "name": "Fever",
            "match": ["fever", "temperature", "chills", "sweating"],
            "risk": "Medium",
            "risk_te": "మధ్యస్థం",
            "emergency": True,
            "advice": "Monitor temperature and consult a doctor if fever is high or persistent.",
            "advice_te": "జ్వరం ఎక్కువగా ఉంటే లేదా కొనసాగితే వైద్యుడిని సంప్రదించండి.",
            "medicines": ["Paracetamol", "ORS"]
        },
        {
            "name": "Viral Infection",
            "match": ["body", "pain", "fatigue", "weakness", "tired"],
            "risk": "Medium",
            "risk_te": "మధ్యస్థం",
            "emergency": False,
            "advice": "Take sufficient rest, drink fluids, and avoid physical exertion.",
            "advice_te": "సరిపడా విశ్రాంతి తీసుకోండి, ద్రవాలు త్రాగండి.",
            "medicines": ["Paracetamol", "ORS", "Rest"]
        },
        {
            "name": "Stomach Infection",
            "match": ["stomach", "vomiting", "nausea", "diarrhea"],
            "risk": "Medium",
            "risk_te": "మధ్యస్థం",
            "emergency": True,
            "advice": "Drink ORS frequently and consult a doctor if dehydration occurs.",
            "advice_te": "ORS ద్రవాలు త్రాగండి, నీరసం ఉంటే వైద్యుడిని సంప్రదించండి.",
            "medicines": ["ORS", "Zinc supplements"]
        }
    ]

    best_match = None
    max_score = 0
    matched_symptoms = []

    for disease in diseases:
        current_matches = [s for s in symptoms if any(m in s for m in disease["match"])]
        if len(current_matches) > max_score:
            max_score = len(current_matches)
            best_match = disease
            matched_symptoms = current_matches

    # 🔹 Emergency condition logic
    emergency_flag = False
    if best_match and best_match["emergency"] and max_score >= 2:
        emergency_flag = True

    if best_match and max_score > 0:
        confidence = min(30 + max_score * 20, 95)

        return {
            "disease": best_match["name"],
            "risk": best_match["risk"],
            "risk_te": best_match["risk_te"],
            "confidence": confidence,
            "emergency": emergency_flag,
            "reasons": matched_symptoms,
            "advice": best_match["advice"],
            "advice_te": best_match["advice_te"],
            "medicines": best_match["medicines"]
        }

    # 🔹 Default fallback
    return {
        "disease": "General Health Issue",
        "risk": "Low",
        "risk_te": "తక్కువ",
        "confidence": 20,
        "emergency": False,
        "reasons": ["General symptoms"],
        "advice": "Maintain rest and hydration. Consult a doctor if symptoms persist.",
        "advice_te": "విశ్రాంతి తీసుకోండి, ద్రవాలు త్రాగండి. లక్షణాలు కొనసాగితే వైద్యుడిని సంప్రదించండి.",
        "medicines": ["Rest", "Fluids"]
    }
