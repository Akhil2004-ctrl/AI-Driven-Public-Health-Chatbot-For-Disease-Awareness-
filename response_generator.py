def generate_response(intent, disease_data, lang):
    if intent == "greeting":
        return "Hello! 👋 Please tell me your symptoms."

    if intent == "symptom_analysis" and disease_data:
        return (
            f"It looks like you may have **{disease_data['disease']}**.\n"
            f"Risk Level: **{disease_data['risk']}**.\n"
            "Would you like to know prevention tips or care advice?"
        )

    if intent == "prevention" and disease_data:
        return disease_data["prevention"]

    if intent == "risk" and disease_data:
        return f"The risk level is **{disease_data['risk']}**."

    return "Can you please describe your symptoms in more detail?"
