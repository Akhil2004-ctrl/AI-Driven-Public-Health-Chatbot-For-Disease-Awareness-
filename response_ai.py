def build_response(intent, data):
    """
    Builds final chatbot response including
    emergency alerts & medicine suggestions
    """

    if not data:
        return {
            "text": "Please describe your symptoms clearly.",
        }

    # 🚨 Emergency alert message
    emergency_text = ""
    if data.get("emergency"):
        emergency_text = (
            "\n\n🚨 EMERGENCY ALERT 🚨\n"
            "Please consult a doctor immediately.\n\n"
            "🚨 అత్యవసర హెచ్చరిక 🚨\n"
            "దయచేసి వెంటనే వైద్యుడిని సంప్రదించండి."
        )

    # 💊 Medicine list
    medicine_text = ""
    if data.get("medicines"):
        medicine_text = (
            "\n\n💊 Suggested Medicines (Awareness Only):\n- " +
            "\n- ".join(data["medicines"])
        )

    return {
        "text": (
            f"Possible Condition: {data['disease']}\n"
            f"Risk Level: {data['risk']} ({data['confidence']}%)\n"
            f"Reason: {', '.join(data['reasons'])}\n\n"
            f"సంభావ్య వ్యాధి: {data['disease']}\n"
            f"ప్రమాద స్థాయి: {data['risk_te']} ({data['confidence']}%)"
            + emergency_text
        ),
        "disease": data["disease"],
        "risk": data["risk"],
        "confidence": data["confidence"],
        "advice": data["advice"],
        "advice_te": data["advice_te"],
        "medicines": data["medicines"],
        "emergency": data["emergency"]
    }
