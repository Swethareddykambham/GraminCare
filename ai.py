# # ai.py
# # ==========================================
# # GraminCare - AI Symptom Analysis
# # ==========================================

# SYMPTOMS = {

#     "fever": [
#         "fever",
#         "temperature",
#         "జ్వరం",
#         "बुखार"
#     ],

#     "cough": [
#         "cough",
#         "దగ్గు",
#         "खांसी"
#     ],

#     "headache": [
#         "headache",
#         "తలనొప్పి",
#         "सिर दर्द"
#     ],

#     "vomiting": [
#         "vomiting",
#         "vomit",
#         "వాంతులు",
#         "उल्टी"
#     ],

#     "diarrhea": [
#         "diarrhea",
#         "loose motion",
#         "విరేచనాలు",
#         "दस्त"
#     ],

#     "breathing_problem": [
#         "difficulty breathing",
#         "breathing problem",
#         "shortness of breath",
#         "శ్వాస తీసుకోవడం కష్టం",
#         "सांस लेने में परेशानी"
#     ],

#     "chest_pain": [
#         "chest pain",
#         "ఛాతి నొప్పి",
#         "सीने में दर्द"
#     ],

#     "unconscious": [
#         "unconscious",
#         "not conscious",
#         "స్పృహ కోల్పోవడం",
#         "बेहोशी"
#     ],

#     "severe_bleeding": [
#         "severe bleeding",
#         "heavy bleeding",
#         "తీవ్రమైన రక్తస్రావం",
#         "बहुत ज्यादा खून बहना"
#     ]
# }


# HIGH_RISK = {
#     "breathing_problem",
#     "chest_pain",
#     "unconscious",
#     "severe_bleeding"
# }


# MODERATE_RISK = {
#     "fever",
#     "cough",
#     "vomiting",
#     "diarrhea",
#     "headache"
# }


# def detect_symptoms(text):

#     text = text.lower()

#     detected = []

#     for symptom, keywords in SYMPTOMS.items():

#         for keyword in keywords:

#             if keyword.lower() in text:

#                 detected.append(symptom)

#                 break

#     return detected


# def assess_risk(symptoms):

#     symptoms = set(symptoms)

#     if symptoms.intersection(HIGH_RISK):

#         return "HIGH"

#     if symptoms.intersection(MODERATE_RISK):

#         return "MODERATE"

#     return "LOW"


# def get_recommendation(risk):

#     if risk == "HIGH":

#         return (
#             "Your symptoms may require urgent professional "
#             "medical evaluation. Please seek immediate "
#             "medical care or contact emergency services."
#         )

#     elif risk == "MODERATE":

#         return (
#             "Your symptoms may require medical attention. "
#             "Please consider consulting a healthcare professional "
#             "and monitor your symptoms."
#         )

#     else:

#         return (
#             "No high-risk symptom was detected from the "
#             "information provided. Rest, stay hydrated, "
#             "and monitor your symptoms. Consult a healthcare "
#             "professional if symptoms worsen."
#         )


# def analyze_symptoms(text):

#     symptoms = detect_symptoms(text)

#     risk = assess_risk(symptoms)

#     recommendation = get_recommendation(risk)

#     escalation = risk == "HIGH"

#     return {
#         "input": text,
#         "symptoms": symptoms,
#         "risk": risk,
#         "recommendation": recommendation,
#         "escalation": escalation
#     }



# ai.py
# Purpose: Rule‑based symptom extraction and risk triage (explainable, non‑diagnostic).
# Dependencies: re, datetime

import re
import datetime

# Symptom dictionary: keyword → (symptom_name, risk_level)
SYMPTOM_DICT = {
    # HIGH risk
    "chest pain": ("Chest pain", "HIGH"),
    "chest tightness": ("Chest tightness", "HIGH"),
    "difficulty breathing": ("Difficulty breathing", "HIGH"),
    "breathing difficulty": ("Breathing difficulty", "HIGH"),
    "shortness of breath": ("Shortness of breath", "HIGH"),
    "unconscious": ("Unconsciousness", "HIGH"),
    "unconsciousness": ("Unconsciousness", "HIGH"),
    "fainted": ("Unconsciousness", "HIGH"),
    "severe bleeding": ("Severe bleeding", "HIGH"),
    "heavy bleeding": ("Heavy bleeding", "HIGH"),
    "stroke": ("Stroke symptoms", "HIGH"),
    "seizure": ("Seizure", "HIGH"),
    "fitting": ("Seizure", "HIGH"),
    "poisoning": ("Poisoning", "HIGH"),
    "poison": ("Poisoning", "HIGH"),
    # MODERATE risk
    "fever": ("Fever", "MODERATE"),
    "high fever": ("High fever", "MODERATE"),
    "vomiting": ("Vomiting", "MODERATE"),
    "vomit": ("Vomiting", "MODERATE"),
    "diarrhea": ("Diarrhea", "MODERATE"),
    "loose motion": ("Diarrhea", "MODERATE"),
    "headache": ("Headache", "MODERATE"),
    "severe headache": ("Severe headache", "MODERATE"),
    "body ache": ("Body ache", "MODERATE"),
    "muscle pain": ("Muscle pain", "MODERATE"),
    "cough": ("Cough", "MODERATE"),
    "persistent cough": ("Persistent cough", "MODERATE"),
    "cold": ("Cold", "MODERATE"),
    "runny nose": ("Runny nose", "MODERATE"),
    "sore throat": ("Sore throat", "MODERATE"),
    "fatigue": ("Fatigue", "MODERATE"),
    "weakness": ("Weakness", "MODERATE"),
    "dizziness": ("Dizziness", "MODERATE"),
    "nausea": ("Nausea", "MODERATE"),
    # LOW risk (default)
}

PHRASE_LIST = sorted(SYMPTOM_DICT.keys(), key=len, reverse=True)

def normalize_text(text: str) -> str:
    """Lowercase, remove extra spaces, keep punctuation for sentence splitting."""
    text = text.lower().strip()
    text = re.sub(r'\s+', ' ', text)
    return text

def detect_symptoms(text: str):
    """Extract known symptoms from text. Returns list of (symptom_name, risk_level)."""
    normalized = normalize_text(text)
    detected = []
    for phrase in PHRASE_LIST:
        if phrase in normalized:
            symptom, risk = SYMPTOM_DICT[phrase]
            if symptom not in [d[0] for d in detected]:
                detected.append((symptom, risk))
    words = normalized.split()
    for word in words:
        if len(word) < 3:
            continue
        if word in SYMPTOM_DICT:
            symptom, risk = SYMPTOM_DICT[word]
            if symptom not in [d[0] for d in detected]:
                detected.append((symptom, risk))
    return detected

def assess_risk(detected_symptoms):
    """Determine overall risk level and reason."""
    if not detected_symptoms:
        return "LOW", "No specific symptoms detected.", False
    risk_levels = [risk for _, risk in detected_symptoms]
    if "HIGH" in risk_levels:
        return "HIGH", "Potentially serious symptoms were detected. Urgent evaluation is advised.", True
    elif "MODERATE" in risk_levels:
        return "MODERATE", "Symptoms that may need medical attention. Please monitor closely.", False
    else:
        return "LOW", "Mild or non‑specific symptoms. Rest and stay hydrated.", False

def generate_recommendation(risk_level, detected_symptoms, lang="en"):
    """Return a simple, non‑diagnostic recommendation."""
    if risk_level == "HIGH":
        return "Seek immediate professional medical evaluation. Call 112 if the condition is life‑threatening."
    elif risk_level == "MODERATE":
        return "Consider visiting a healthcare professional. Monitor your symptoms and rest."
    else:
        return "Take rest, stay hydrated, and monitor your symptoms. If they worsen, seek medical advice."

def analyze_symptoms(text: str, lang="en"):
    """Main entry point for AI pipeline. Returns structured dict."""
    normalized = normalize_text(text)
    detected = detect_symptoms(normalized)
    symptoms_list = [s for s, _ in detected] if detected else []
    risk_level, reason, escalation = assess_risk(detected)
    recommendation = generate_recommendation(risk_level, detected, lang)
    return {
        "original_text": text,
        "normalized_text": normalized,
        "symptoms": symptoms_list,
        "risk_level": risk_level,
        "risk_reason": reason,
        "recommendation": recommendation,
        "escalation_required": escalation,
        "timestamp": datetime.datetime.now().isoformat()
    }