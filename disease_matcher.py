import json

with open("data/diseases.json") as f:
    diseases = json.load(f)

def match_disease(symptoms):
    for disease, info in diseases.items():
        if any(s in info["symptoms"] for s in symptoms):
            return disease, info
    return None, None
