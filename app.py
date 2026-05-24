import json
from flask import Flask, request, jsonify, render_template, send_file

# -----------------------------
# AI Chatbot Core
# -----------------------------
from ai_engine.chatbot_core import chatbot_reply

# -----------------------------
# Face & Visual Indicator Detection (OpenCV)
# -----------------------------
from vision_engine.face_detector import detect_face

# -----------------------------
# PDF Report Generator
# -----------------------------
from report_engine.pdf_report import generate_pdf


app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

# --------------------------------------------------
# SCAN RESULT LANGUAGE MAP (EN + TE)
# --------------------------------------------------
SCAN_RESULT_MAP = {
    "fatigue": {
        "en": "Fatigue",
        "te": "అలసటగా ఉన్న సూచనలు కనిపిస్తున్నాయి"
    },
    "normal": {
        "en": "Normal",
        "te": "సాధారణంగా ఉంది"
    },
    "no_person": {
        "en": "No Person Detected",
        "te": "వ్యక్తి కనిపించలేదు"
    },
    "unknown": {
        "en": "Unknown",
        "te": "స్పష్టమైన సమాచారం లభించలేదు"
    },
    "error": {
        "en": "Error",
        "te": "సాంకేతిక లోపం ఏర్పడింది"
    }
}

# --------------------------------------------------
# HOME ROUTE (DASHBOARD)
# --------------------------------------------------
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


# --------------------------------------------------
# CAMERA SCAN ROUTE (AUTO VISUAL DETECTION)
# --------------------------------------------------
@app.route("/scan-body", methods=["POST"])
def scan_body():
    """
    Receives base64 image from browser camera
    Returns scan result in English + Telugu
    """
    data = request.get_json(force=True)
    image = data.get("image")

    if not image:
        result = "unknown"
    else:
        try:
            result = detect_face(image)
        except:
            result = "error"

    text = SCAN_RESULT_MAP.get(result, SCAN_RESULT_MAP["unknown"])

    return jsonify({
        "visual_hint": result,
        "scan_en": text["en"],
        "scan_te": text["te"]
    })


# --------------------------------------------------
# CHAT ROUTE (AI + NLP + CONTEXT + CAMERA)
# --------------------------------------------------
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)

    user_id = data.get("user_id", "default")
    message = data.get("message", "").strip()
    visual_hint = data.get("visual_hint")

    if not message:
        return jsonify({
            "text": "Please enter symptoms.\n\nదయచేసి లక్షణాలను నమోదు చేయండి."
        })

    reply = chatbot_reply(user_id, message, visual_hint)
    return jsonify(reply)


# --------------------------------------------------
# PDF REPORT DOWNLOAD
# --------------------------------------------------
@app.route("/download-report", methods=["POST"])
def download_report():
    data = request.get_json(force=True)

    try:
        file_path = generate_pdf(data)
        return send_file(
            file_path,
            as_attachment=True,
            download_name="AI_Health_Report.pdf"
        )
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        })


# --------------------------------------------------
# HOSPITAL LOCATOR
# --------------------------------------------------
@app.route("/find-hospitals", methods=["POST"])
def find_hospitals():
    data = request.get_json(force=True)
    city = data.get("city", "").lower()

    try:
        with open("data/hospitals.json", "r", encoding="utf-8") as f:
            hospitals = json.load(f)

        return jsonify({
            "city": city,
            "hospitals": hospitals.get(city, [])
        })
    except Exception as e:
        return jsonify({
            "city": city,
            "hospitals": [],
            "error": str(e)
        })


# --------------------------------------------------
# EMERGENCY CONTACT INFO
# --------------------------------------------------
@app.route("/emergency-contact", methods=["GET"])
def emergency_contact():
    return jsonify({
        "ambulance": "108",
        "emergency": "112",
        "health_helpline": "104"
    })


# --------------------------------------------------
# SERVER START
# --------------------------------------------------
if __name__ == "__main__":
    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
