def analyze_disease(symptoms):
    if "cold" in symptoms:
        return {
            "disease": "Common Cold",
            "risk": "Low",
            "prevention": "Drink warm fluids, rest well, maintain hygiene."
        }
    return None
