# # language.py
# # ==========================================
# # GraminCare - Language Management
# # ==========================================

# LANGUAGE_NAMES = {

#     "en": "English",

#     "te": "Telugu",

#     "hi": "Hindi",

#     "ta": "Tamil",

#     "kn": "Kannada",

#     "ml": "Malayalam",

#     "mr": "Marathi",

#     "bn": "Bengali",

#     "unknown": "Unknown"
# }


# def get_language_name(code):

#     return LANGUAGE_NAMES.get(
#         code,
#         code
#     )


# def get_response(language, risk):

#     responses = {

#         "English": {

#             "LOW":
#                 "Your symptoms appear mild based on the information provided. Please rest, stay hydrated and monitor your symptoms.",

#             "MODERATE":
#                 "Your symptoms may require medical attention. Please consider consulting a healthcare professional.",

#             "HIGH":
#                 "Your symptoms may require urgent professional medical evaluation. Please seek immediate medical care."
#         },

#         "తెలుగు": {

#             "LOW":
#                 "మీరు తెలిపిన సమాచారం ప్రకారం తీవ్రమైన లక్షణాలు గుర్తించబడలేదు. విశ్రాంతి తీసుకోండి, తగినంత నీరు తాగండి మరియు లక్షణాలను గమనించండి.",

#             "MODERATE":
#                 "మీ లక్షణాలకు వైద్యుల సలహా అవసరం కావచ్చు. దయచేసి ఆరోగ్య నిపుణుడిని సంప్రదించండి.",

#             "HIGH":
#                 "మీ లక్షణాలకు అత్యవసర వైద్య సహాయం అవసరం కావచ్చు. దయచేసి వెంటనే సమీపంలోని వైద్య కేంద్రాన్ని సంప్రదించండి."
#         },

#         "हिंदी": {

#             "LOW":
#                 "आपके द्वारा दी गई जानकारी के आधार पर गंभीर लक्षण नहीं मिले। आराम करें, पर्याप्त पानी पिएं और अपने लक्षणों पर नजर रखें।",

#             "MODERATE":
#                 "आपके लक्षणों के लिए चिकित्सकीय सलाह की आवश्यकता हो सकती है। कृपया स्वास्थ्य विशेषज्ञ से सलाह लें।",

#             "HIGH":
#                 "आपके लक्षणों के लिए तुरंत चिकित्सा सहायता की आवश्यकता हो सकती है। कृपया तुरंत नजदीकी स्वास्थ्य केंद्र जाएं।"
#         }
#     }

#     return responses.get(
#         language,
#         responses["English"]
#     ).get(
#         risk,
#         responses["English"]["LOW"]
#     )




# language.py
# Purpose: Provide UI translations for English, Telugu, Hindi.
# Dependencies: None.
# Design: Simple dictionary mapping, easy to extend.

SUPPORTED_LANGUAGES = {
    "en": "English",
    "te": "Telugu",
    "hi": "Hindi"
}

# All user‑facing strings
T = {
    "en": {
        "app_title": "GraminCare",
        "tagline": "Accessible healthcare assistance for every community.",
        "disclaimer": "GraminCare provides healthcare assistance and risk guidance. It does not replace professional medical diagnosis or treatment.",
        "nav_home": "🏠 Home",
        "nav_consult": "💬 Start Consultation",
        "nav_hospitals": "🏥 Find Healthcare",
        "nav_appointment": "📅 Request Appointment",
        "nav_medicines": "💊 Medicine Reminders",
        "nav_records": "📋 Health Records",
        "nav_emergency": "🚨 Emergency Help",
        "nav_admin": "📊 Professional Dashboard",
        "lang_select": "🌐 Language",
        "emergency_number": "112",
        "emergency_call": "📞 Call 112",
        "emergency_title": "⚠️ Emergency Assistance",
        "emergency_instruction": "If you or someone near you has a life‑threatening condition, call 112 immediately.",
        "consult_title": "Consult GraminCare",
        "consult_placeholder": "Describe how you feel...",
        "consult_submit": "Send",
        "consult_voice": "🎤 Speak",
        "voice_unavailable": "Voice input is not available. Please type your message.",
        "risk_low": "🟢 LOW",
        "risk_moderate": "🟡 MODERATE",
        "risk_high": "🔴 HIGH",
        "risk_explanation": "Risk Explanation",
        "recommendation": "Recommendation",
        "escalation_required": "🚨 Professional evaluation recommended.",
        "detected_symptoms": "Detected symptoms:",
        "no_symptoms": "No specific symptoms detected. Please provide more details.",
        "save_record": "Consultation saved to Health Records.",
        "hospital_title": "Nearby Healthcare Facilities",
        "hospital_demo_label": "(Demo data – verify before use)",
        "hospital_name": "Name",
        "hospital_type": "Type",
        "hospital_distance": "Distance",
        "hospital_phone": "Phone",
        "hospital_services": "Services",
        "hospital_emergency": "Emergency",
        "appointment_title": "Request an Appointment",
        "appointment_name": "Patient name",
        "appointment_facility": "Select facility",
        "appointment_date": "Preferred date",
        "appointment_time": "Preferred time",
        "appointment_reason": "Reason for visit",
        "appointment_submit": "Submit Request",
        "appointment_status_pending": "Pending",
        "appointment_status_confirmed": "Confirmed",
        "appointment_status_completed": "Completed",
        "appointment_status_cancelled": "Cancelled",
        "appointment_list": "My Appointments",
        "medicine_title": "Medicine Reminders",
        "medicine_name": "Medicine / treatment name",
        "medicine_instructions": "Instructions (e.g., take with food)",
        "medicine_time": "Reminder time",
        "medicine_add": "Add Reminder",
        "medicine_status": "Status",
        "medicine_taken": "Taken",
        "medicine_not_taken": "Not taken",
        "medicine_disclaimer": "⚠️ Enter only information given by a qualified healthcare professional. GraminCare does not prescribe dosages.",
        "records_title": "Health Records",
        "records_consultation": "Consultation",
        "records_timestamp": "Date & Time",
        "records_symptoms": "Symptoms",
        "records_risk": "Risk Level",
        "records_guidance": "Guidance provided",
        "records_empty": "No health records yet.",
        "admin_title": "Professional Dashboard (Prototype)",
        "admin_stats": "📊 Statistics",
        "admin_total": "Total consultations",
        "admin_low": "Low risk",
        "admin_moderate": "Moderate risk",
        "admin_high": "High risk",
        "admin_escalated": "Escalated cases",
        "admin_appointments": "Appointment requests",
        "admin_escalation_title": "Escalated Cases",
        "admin_case_id": "Case ID",
        "admin_case_symptoms": "Symptoms",
        "admin_case_risk": "Risk",
        "admin_case_status": "Status",
        "admin_status_open": "Open",
        "admin_status_reviewing": "Under review",
        "admin_status_resolved": "Resolved",
        "admin_mark_reviewing": "Mark reviewing",
        "admin_mark_resolved": "Resolve",
        "admin_no_escalations": "No escalated cases.",
        "admin_no_appointments": "No appointment requests."
    },
    "te": {
        "app_title": "గ్రామీణ్ కేర్",
        "tagline": "ప్రతి సమాజానికి అందుబాటులో ఉండే ఆరోగ్య సహాయం.",
        "disclaimer": "గ్రామీణ్ కేర్ ఆరోగ్య సహాయం మరియు ప్రమాద మార్గదర్శకత్వాన్ని అందిస్తుంది. ఇది వృత్తిపరమైన వైద్య నిర్ధారణ లేదా చికిత్సను భర్తీ చేయదు.",
        "nav_home": "🏠 ముఖపుట",
        "nav_consult": "💬 సంప్రదింపులు",
        "nav_hospitals": "🏥 ఆసుపత్రి",
        "nav_appointment": "📅 అపాయింట్మెంట్",
        "nav_medicines": "💊 మందుల రిమైండర్",
        "nav_records": "📋 ఆరోగ్య రికార్డులు",
        "nav_emergency": "🚨 అత్యవసర సహాయం",
        "nav_admin": "📊 ప్రొఫెషనల్ డాష్బోర్డ్",
        "lang_select": "🌐 భాష",
        "emergency_number": "112",
        "emergency_call": "📞 112 కి కాల్ చేయండి",
        "emergency_title": "⚠️ అత్యవసర సహాయం",
        "emergency_instruction": "మీకు లేదా మీ సమీపంలో ఎవరికైనా ప్రాణాంతక పరిస్థితి ఉంటే, వెంటనే 112 కి కాల్ చేయండి.",
        "consult_title": "గ్రామీణ్ కేర్ ను సంప్రదించండి",
        "consult_placeholder": "మీరు ఎలా ఉన్నారో వివరించండి...",
        "consult_submit": "పంపండి",
        "consult_voice": "🎤 మాట్లాడండి",
        "voice_unavailable": "వాయిస్ ఇన్పుట్ అందుబాటులో లేదు. దయచేసి మీ సందేశాన్ని టైప్ చేయండి.",
        "risk_low": "🟢 తక్కువ",
        "risk_moderate": "🟡 మధ్యస్థ",
        "risk_high": "🔴 అధిక",
        "risk_explanation": "ప్రమాద వివరణ",
        "recommendation": "సిఫార్సు",
        "escalation_required": "🚨 వృత్తిపరమైన మూల్యాంకనం సిఫార్సు చేయబడింది.",
        "detected_symptoms": "గుర్తించిన లక్షణాలు:",
        "no_symptoms": "నిర్దిష్ట లక్షణాలు ఏవీ గుర్తించబడలేదు. దయచేసి మరింత సమాచారం అందించండి.",
        "save_record": "సంప్రదింపు ఆరోగ్య రికార్డులలో భద్రపరచబడింది.",
        "hospital_title": "సమీప ఆరోగ్య కేంద్రాలు",
        "hospital_demo_label": "(డెమో డేటా – ఉపయోగించే ముందు ధృవీకరించండి)",
        "hospital_name": "పేరు",
        "hospital_type": "రకం",
        "hospital_distance": "దూరం",
        "hospital_phone": "ఫోన్",
        "hospital_services": "సేవలు",
        "hospital_emergency": "అత్యవసర",
        "appointment_title": "అపాయింట్మెంట్ అభ్యర్థించండి",
        "appointment_name": "రోగి పేరు",
        "appointment_facility": "కేంద్రాన్ని ఎంచుకోండి",
        "appointment_date": "ఇష్టపడే తేదీ",
        "appointment_time": "ఇష్టపడే సమయం",
        "appointment_reason": "సందర్శన కారణం",
        "appointment_submit": "అభ్యర్థన సమర్పించండి",
        "appointment_status_pending": "పెండింగ్",
        "appointment_status_confirmed": "నిర్ధారించబడింది",
        "appointment_status_completed": "పూర్తయింది",
        "appointment_status_cancelled": "రద్దు చేయబడింది",
        "appointment_list": "నా అపాయింట్మెంట్లు",
        "medicine_title": "మందుల రిమైండర్లు",
        "medicine_name": "మందు / చికిత్స పేరు",
        "medicine_instructions": "సూచనలు (ఉదా., భోజనంతో తీసుకోండి)",
        "medicine_time": "రిమైండర్ సమయం",
        "medicine_add": "రిమైండర్ జోడించండి",
        "medicine_status": "స్థితి",
        "medicine_taken": "తీసుకున్నారు",
        "medicine_not_taken": "తీసుకోలేదు",
        "medicine_disclaimer": "⚠️ అర్హత కలిగిన ఆరోగ్య నిపుణుడు అందించిన సమాచారాన్ని మాత్రమే నమోదు చేయండి. గ్రామీణ్ కేర్ మోతాదులను సూచించదు.",
        "records_title": "ఆరోగ్య రికార్డులు",
        "records_consultation": "సంప్రదింపు",
        "records_timestamp": "తేదీ & సమయం",
        "records_symptoms": "లక్షణాలు",
        "records_risk": "ప్రమాద స్థాయి",
        "records_guidance": "అందించిన మార్గదర్శకత్వం",
        "records_empty": "ఇంకా ఆరోగ్య రికార్డులు లేవు.",
        "admin_title": "ప్రొఫెషనల్ డాష్బోర్డ్ (నమూనా)",
        "admin_stats": "📊 గణాంకాలు",
        "admin_total": "మొత్తం సంప్రదింపులు",
        "admin_low": "తక్కువ ప్రమాదం",
        "admin_moderate": "మధ్యస్థ ప్రమాదం",
        "admin_high": "అధిక ప్రమాదం",
        "admin_escalated": "పెంచిన కేసులు",
        "admin_appointments": "అపాయింట్మెంట్ అభ్యర్థనలు",
        "admin_escalation_title": "పెంచిన కేసులు",
        "admin_case_id": "కేస్ ID",
        "admin_case_symptoms": "లక్షణాలు",
        "admin_case_risk": "ప్రమాదం",
        "admin_case_status": "స్థితి",
        "admin_status_open": "ఓపెన్",
        "admin_status_reviewing": "సమీక్షలో",
        "admin_status_resolved": "పరిష్కరించబడింది",
        "admin_mark_reviewing": "సమీక్షలో గుర్తించండి",
        "admin_mark_resolved": "పరిష్కరించండి",
        "admin_no_escalations": "పెంచిన కేసులు లేవు.",
        "admin_no_appointments": "అపాయింట్మెంట్ అభ్యర్థనలు లేవు."
    },
    "hi": {
        "app_title": "ग्रामीण केयर",
        "tagline": "हर समुदाय के लिए सुलभ स्वास्थ्य सहायता।",
        "disclaimer": "ग्रामीण केयर स्वास्थ्य सहायता और जोखिम मार्गदर्शन प्रदान करता है। यह पेशेवर चिकित्सा निदान या उपचार का स्थान नहीं लेता।",
        "nav_home": "🏠 होम",
        "nav_consult": "💬 परामर्श शुरू करें",
        "nav_hospitals": "🏥 अस्पताल खोजें",
        "nav_appointment": "📅 अपॉइंटमेंट मांगें",
        "nav_medicines": "💊 दवा रिमाइंडर",
        "nav_records": "📋 स्वास्थ्य रिकॉर्ड",
        "nav_emergency": "🚨 आपातकालीन सहायता",
        "nav_admin": "📊 व्यावसायिक डैशबोर्ड",
        "lang_select": "🌐 भाषा",
        "emergency_number": "112",
        "emergency_call": "📞 112 पर कॉल करें",
        "emergency_title": "⚠️ आपातकालीन सहायता",
        "emergency_instruction": "यदि आपको या आपके आसपास किसी को जानलेवा स्थिति है, तो तुरंत 112 पर कॉल करें।",
        "consult_title": "ग्रामीण केयर से परामर्श लें",
        "consult_placeholder": "अपनी स्थिति बताएं...",
        "consult_submit": "भेजें",
        "consult_voice": "🎤 बोलें",
        "voice_unavailable": "वॉइस इनपुट उपलब्ध नहीं है। कृपया अपना संदेश टाइप करें।",
        "risk_low": "🟢 कम",
        "risk_moderate": "🟡 मध्यम",
        "risk_high": "🔴 उच्च",
        "risk_explanation": "जोखिम स्पष्टीकरण",
        "recommendation": "सिफारिश",
        "escalation_required": "🚨 पेशेवर मूल्यांकन की सिफारिश की जाती है।",
        "detected_symptoms": "पहचाने गए लक्षण:",
        "no_symptoms": "कोई विशिष्ट लक्षण नहीं मिले। कृपया अधिक जानकारी दें।",
        "save_record": "परामर्श स्वास्थ्य रिकॉर्ड में सहेजा गया।",
        "hospital_title": "आसपास के स्वास्थ्य केंद्र",
        "hospital_demo_label": "(डेमो डेटा – उपयोग से पहले सत्यापित करें)",
        "hospital_name": "नाम",
        "hospital_type": "प्रकार",
        "hospital_distance": "दूरी",
        "hospital_phone": "फोन",
        "hospital_services": "सेवाएँ",
        "hospital_emergency": "आपातकालीन",
        "appointment_title": "अपॉइंटमेंट अनुरोध करें",
        "appointment_name": "रोगी का नाम",
        "appointment_facility": "केंद्र चुनें",
        "appointment_date": "पसंदीदा तारीख",
        "appointment_time": "पसंदीदा समय",
        "appointment_reason": "यात्रा का कारण",
        "appointment_submit": "अनुरोध भेजें",
        "appointment_status_pending": "लंबित",
        "appointment_status_confirmed": "पुष्टि की गई",
        "appointment_status_completed": "पूर्ण",
        "appointment_status_cancelled": "रद्द",
        "appointment_list": "मेरी अपॉइंटमेंट्स",
        "medicine_title": "दवा रिमाइंडर",
        "medicine_name": "दवा / उपचार का नाम",
        "medicine_instructions": "निर्देश (जैसे, भोजन के साथ लें)",
        "medicine_time": "रिमाइंडर समय",
        "medicine_add": "रिमाइंडर जोड़ें",
        "medicine_status": "स्थिति",
        "medicine_taken": "ले लिया",
        "medicine_not_taken": "नहीं लिया",
        "medicine_disclaimer": "⚠️ केवल वही जानकारी दर्ज करें जो किसी योग्य स्वास्थ्य पेशेवर ने दी हो। ग्रामीण केयर खुराक नहीं लिखता।",
        "records_title": "स्वास्थ्य रिकॉर्ड",
        "records_consultation": "परामर्श",
        "records_timestamp": "तारीख और समय",
        "records_symptoms": "लक्षण",
        "records_risk": "जोखिम स्तर",
        "records_guidance": "दिया गया मार्गदर्शन",
        "records_empty": "अभी कोई स्वास्थ्य रिकॉर्ड नहीं है।",
        "admin_title": "व्यावसायिक डैशबोर्ड (नमूना)",
        "admin_stats": "📊 आंकड़े",
        "admin_total": "कुल परामर्श",
        "admin_low": "कम जोखिम",
        "admin_moderate": "मध्यम जोखिम",
        "admin_high": "उच्च जोखिम",
        "admin_escalated": "बढ़ाए गए मामले",
        "admin_appointments": "अपॉइंटमेंट अनुरोध",
        "admin_escalation_title": "बढ़ाए गए मामले",
        "admin_case_id": "केस ID",
        "admin_case_symptoms": "लक्षण",
        "admin_case_risk": "जोखिम",
        "admin_case_status": "स्थिति",
        "admin_status_open": "खुला",
        "admin_status_reviewing": "समीक्षा में",
        "admin_status_resolved": "हल किया गया",
        "admin_mark_reviewing": "समीक्षा में चिह्नित करें",
        "admin_mark_resolved": "हल करें",
        "admin_no_escalations": "कोई बढ़ाया गया मामला नहीं।",
        "admin_no_appointments": "कोई अपॉइंटमेंट अनुरोध नहीं।"
    }
}

def get_text(lang: str, key: str) -> str:
    """Return localized string for given language and key."""
    return T.get(lang, T["en"]).get(key, key)