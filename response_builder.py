def get_follow_up(disease):
    questions = {
        "cold": "Do you have cough or sneezing? How many days?",
        "fever": "How many days do you have fever? Is temperature high?",
        "Unknown": "Do you have any other symptoms like pain or weakness?"
    }
    return questions.get(disease, "Please describe more symptoms.")


def build_response(info, disease):
    return {
        "risk_en": info["risk_en"],
        "risk_te": info["risk_te"],
        "guidance_en": info["guidance_en"],
        "guidance_te": info["guidance_te"],
        "follow_up": get_follow_up(disease)
    }
