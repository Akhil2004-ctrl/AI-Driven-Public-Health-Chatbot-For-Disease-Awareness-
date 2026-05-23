import difflib

# ------------------------------------------------
# SPELL CORRECTION (ENGLISH)
# ------------------------------------------------
KNOWN_SYMPTOMS = [
    "cold", "fever", "cough", "headache", "body pain",
    "stomach pain", "vomiting", "diarrhea",
    "weakness", "fatigue", "chest pain", "breathing problem"
]

def correct_spelling(word):
    match = difflib.get_close_matches(word, KNOWN_SYMPTOMS, n=1, cutoff=0.7)
    return match[0] if match else word


# ------------------------------------------------
# DISEASE KNOWLEDGE BASE (STRICT + BILINGUAL)
# ------------------------------------------------
DISEASES = {
    "Common Cold": {
        "required_en": ["cold"],
        "required_te": ["జలుబు"],
        "risk_en": "Low",
        "risk_te": "తక్కువ",

        "treatment_en": [
            "Take adequate rest",
            "Drink warm fluids",
            "Avoid cold exposure"
        ],
        "treatment_te": [
            "సరిపడా విశ్రాంతి తీసుకోండి",
            "వెచ్చని ద్రవాలు త్రాగండి",
            "చలిని నివారించండి"
        ],

        "guidance_en": [
            "Monitor symptoms daily",
            "Consult doctor if cold lasts more than 3 days"
        ],
        "guidance_te": [
            "ప్రతిరోజూ లక్షణాలను గమనించండి",
            "3 రోజులు మించినా తగ్గకపోతే వైద్యుడిని సంప్రదించండి"
        ]
    },

    "Fever": {
        "required_en": ["fever"],
        "required_te": ["జ్వరం"],
        "risk_en": "Medium",
        "risk_te": "మధ్యస్థం",

        "treatment_en": [
            "Take rest",
            "Drink plenty of fluids",
            "Use paracetamol if required (awareness only)"
        ],
        "treatment_te": [
            "విశ్రాంతి తీసుకోండి",
            "ఎక్కువ ద్రవాలు త్రాగండి",
            "అవసరమైతే పారాసిటమాల్ ఉపయోగించండి (అవగాహన కోసం మాత్రమే)"
        ],

        "guidance_en": [
            "Check temperature regularly",
            "Visit doctor if fever lasts more than 2 days"
        ],
        "guidance_te": [
            "ఉష్ణోగ్రతను క్రమం తప్పకుండా తనిఖీ చేయండి",
            "2 రోజులు మించినా జ్వరం తగ్గకపోతే వైద్యుడిని సంప్రదించండి"
        ]
    },

    "Stomach Infection": {
        "required_en": ["stomach pain"],
        "required_te": ["కడుపు నొప్పి"],
        "risk_en": "Medium",
        "risk_te": "మధ్యస్థం",

        "treatment_en": [
            "Drink ORS",
            "Eat light food",
            "Avoid outside food"
        ],
        "treatment_te": [
            "ORS ద్రవాలు త్రాగండి",
            "తేలికపాటి ఆహారం తీసుకోండి",
            "బయట ఆహారం నివారించండి"
        ],

        "guidance_en": [
            "Avoid dehydration",
            "Go to hospital if unable to eat or drink"
        ],
        "guidance_te": [
            "డీహైడ్రేషన్ నివారించండి",
            "ఆహారం లేదా నీరు తీసుకోలేకపోతే ఆసుపత్రికి వెళ్లండి"
        ]
    },

    "Emergency Condition": {
        "required_en": ["chest pain"],
        "required_te": ["ఛాతీ నొప్పి"],
        "risk_en": "High",
        "risk_te": "అత్యధిక",
        "emergency": True,

        "treatment_en": [],
        "treatment_te": [],

        "guidance_en": [
            "Call ambulance immediately",
            "Go to nearest hospital"
        ],
        "guidance_te": [
            "వెంటనే అంబులెన్స్‌కు కాల్ చేయండి",
            "సమీప ఆసుపత్రికి వెళ్లండి"
        ]
    }
}


# ------------------------------------------------
# MAIN CHATBOT FUNCTION (FINAL – MCA READY)
# ------------------------------------------------
def chatbot_reply(user_id, message, visual_hint=None):

    words = [correct_spelling(w.lower()) for w in message.split()]
    joined_text = " ".join(words)

    detected_en = []
    detected_te = []
    risks_en = []
    risks_te = []

    treatments_en, treatments_te = [], []
    guidance_en, guidance_te = [], []
    emergency = False

    for disease, data in DISEASES.items():

        en_match = any(req in joined_text for req in data["required_en"])
        te_match = any(req in message for req in data["required_te"])

        if not (en_match or te_match):
            continue

        detected_en.append(disease)
        detected_te.append(data["required_te"][0])

        risks_en.append(data["risk_en"])
        risks_te.append(data["risk_te"])

        treatments_en.extend(data["treatment_en"])
        treatments_te.extend(data["treatment_te"])

        guidance_en.extend(data["guidance_en"])
        guidance_te.extend(data["guidance_te"])

        if data.get("emergency"):
            emergency = True

    # -----------------------------
    # NO MATCH FOUND
    # -----------------------------
    if not detected_en:
        return {
            "analysis_en": "General health symptoms detected",
            "analysis_te": "సాధారణ ఆరోగ్య లక్షణాలు గుర్తించబడ్డాయి",

            "condition_en": "General Health Issue",
            "condition_te": "సాధారణ ఆరోగ్య సమస్య",

            "risk_en": "Low",
            "risk_te": "తక్కువ",
            "confidence": 20,

            "treatment_methods": ["Take rest", "Drink clean water"],
            "treatment_methods_te": ["విశ్రాంతి తీసుకోండి", "శుభ్రమైన నీరు త్రాగండి"],

            "basic_guidance": ["Consult doctor if symptoms persist"],
            "basic_guidance_te": ["లక్షణాలు కొనసాగితే వైద్యుడిని సంప్రదించండి"],

            "emergency": False
        }

    # -----------------------------
    # OVERALL RISK
    # -----------------------------
    overall_risk_en = "High" if "High" in risks_en else "Medium" if "Medium" in risks_en else "Low"
    overall_risk_te = "అత్యధిక" if overall_risk_en == "High" else "మధ్యస్థం" if overall_risk_en == "Medium" else "తక్కువ"

    return {
        # AI HEALTH ANALYSIS
        "analysis_en": "Possible Condition(s): " + ", ".join(detected_en),
        "analysis_te": "సంభావ్య పరిస్థితి(లు): " + ", ".join(detected_te),

        # HEALTH SUMMARY
        "condition_en": ", ".join(detected_en),
        "condition_te": ", ".join(detected_te),

        "risk_en": overall_risk_en,
        "risk_te": overall_risk_te,
        "confidence": 30 + len(detected_en) * 10,

        # TREATMENT & GUIDANCE
        "treatment_methods": list(set(treatments_en)),
        "treatment_methods_te": list(set(treatments_te)),

        "basic_guidance": list(set(guidance_en)),
        "basic_guidance_te": list(set(guidance_te)),

        "emergency": emergency
    }
