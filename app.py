# # app.py
# # ==========================================
# # 🌾 GRAMINCARE
# # Multilingual Voice-First Healthcare Platform
# # ==========================================

# import streamlit as st
# from datetime import datetime

# from audio_recorder_streamlit import audio_recorder

# from ai import analyze_symptoms
# from voice import transcribe_audio
# from language import get_language_name, get_response

# from hospitals import get_hospitals

# from database import (
#     initialize_database,
#     add_health_record
# )

# from chat_view import chat_page
# from appointment_view import appointment_page
# from medicine_view import medicine_page
# from health_record_view import health_record_page
# from emergency_view import emergency_page
# from admin_view import admin_page


# # ==========================================
# # CONFIGURATION
# # ==========================================

# st.set_page_config(

#     page_title="GraminCare",

#     page_icon="🌾",

#     layout="wide",

#     initial_sidebar_state="expanded"
# )


# # ==========================================
# # INITIALIZE
# # ==========================================

# initialize_database()

# hospitals = get_hospitals()


# # ==========================================
# # SESSION STATE
# # ==========================================

# if "page" not in st.session_state:

#     st.session_state.page = "Home"


# # ==========================================
# # SIDEBAR
# # ==========================================

# with st.sidebar:

#     st.title("🌾 GraminCare")

#     st.caption(
#         "Accessible healthcare assistance"
#     )


#     st.divider()


#     page = st.radio(

#         "Navigation",

#         [
#             "🏠 Home",
#             "💬 AI Consultation",
#             "🎤 Voice Consultation",
#             "🏥 Healthcare",
#             "📅 Appointments",
#             "💊 Medicine Reminders",
#             "📋 Health Records",
#             "🚨 Emergency",
#             "👨‍⚕️ Professional Dashboard"
#         ]
#     )


#     st.divider()


#     st.info(
#         "GraminCare provides preliminary "
#         "healthcare assistance and does not "
#         "replace qualified medical professionals."
#     )


# # ==========================================
# # HOME
# # ==========================================

# if page == "🏠 Home":

#     st.title(
#         "🌾 Welcome to GraminCare"
#     )


#     st.subheader(
#         "Healthcare assistance made simpler, "
#         "multilingual and voice-first."
#     )


#     st.write(
#         "Speak in your preferred language, "
#         "understand your symptoms, find healthcare "
#         "facilities and request support."
#     )


#     st.divider()


#     col1, col2, col3 = st.columns(3)


#     with col1:

#         st.metric(
#             "Languages",
#             "3+"
#         )


#     with col2:

#         st.metric(
#             "Voice Support",
#             "✓"
#         )


#     with col3:

#         st.metric(
#             "Emergency Escalation",
#             "✓"
#         )


#     st.divider()


#     st.header(
#         "How can we help?"
#     )


#     col1, col2 = st.columns(2)


#     with col1:

#         if st.button(
#             "🎤 Start Voice Consultation",
#             use_container_width=True
#         ):

#             st.session_state.page = (
#                 "🎤 Voice Consultation"
#             )

#             st.rerun()


#         if st.button(
#             "💬 Start AI Consultation",
#             use_container_width=True
#         ):

#             st.session_state.page = (
#                 "💬 AI Consultation"
#             )

#             st.rerun()


#     with col2:

#         if st.button(
#             "🏥 Find Healthcare",
#             use_container_width=True
#         ):

#             st.session_state.page = (
#                 "🏥 Healthcare"
#             )

#             st.rerun()


#         if st.button(
#             "🚨 Emergency Help",
#             use_container_width=True
#         ):

#             st.session_state.page = (
#                 "🚨 Emergency"
#             )

#             st.rerun()


# # ==========================================
# # AI CONSULTATION
# # ==========================================

# elif page == "💬 AI Consultation":

#     language = st.selectbox(

#         "Select language",

#         [
#             "English",
#             "తెలుగు",
#             "हिंदी"
#         ]
#     )


#     chat_page(language)


# # ==========================================
# # VOICE CONSULTATION
# # ==========================================

# elif page == "🎤 Voice Consultation":

#     st.header(
#         "🎤 Voice Consultation"
#     )


#     language = st.selectbox(

#         "Preferred response language",

#         [
#             "English",
#             "తెలుగు",
#             "हिंदी"
#         ]
#     )


#     st.write(
#         "Click the microphone and describe "
#         "your symptoms."
#     )


#     audio_bytes = audio_recorder(

#         text="🎤 Click to Speak",

#         recording_color="#ff4b4b",

#         neutral_color="#6c757d",

#         icon_name="microphone",

#         icon_size="2x"
#     )


#     if audio_bytes:

#         st.audio(
#             audio_bytes
#         )


#         with open(
#             "user_audio.wav",
#             "wb"
#         ) as audio_file:

#             audio_file.write(
#                 audio_bytes
#             )


#         with st.spinner(
#             "Understanding your voice..."
#         ):

#             text, detected_language = (
#                 transcribe_audio(
#                     "user_audio.wav"
# #                 )
# #             )


# #         if text:

# #             st.success(
# #                 "Voice recognized!"
# #             )


# #             st.write(
# #                 "**Detected language:**",
# #                 get_language_name(
# #                     detected_language
# #                 )
# #             )


# #             st.write(
# #                 "**You said:**",
# #                 text
# #             )


# #             result = analyze_symptoms(
# #                 text
# #             )


# #             st.divider()


# #             st.subheader(
# #                 "🩺 Assessment"
# #             )


# #             col1, col2 = st.columns(2)


# #             with col1:

# #                 st.write(
# #                     "**Detected Symptoms**"
# #                 )


# #                 if result["symptoms"]:

# #                     for symptom in result["symptoms"]:

# #                         st.write(
# #                             "✓ " +
# #                             symptom.replace(
# #                                 "_",
# #                                 " "
# #                             ).title()
# #                         )

# #                 else:

# #                     st.write(
# #                         "No known symptoms detected."
# #                     )


# #             with col2:

# #                 st.write(
# #                     "**Risk Level**"
# #                 )


# #                 if result["risk"] == "HIGH":

# #                     st.error(
# #                         "🔴 HIGH PRIORITY"
# #                     )

# #                 elif result["risk"] == "MODERATE":

# #                     st.warning(
# #                         "🟡 MODERATE"
# #                     )

# #                 else:

# #                     st.success(
# #                         "🟢 LOW"
# #                     )


# #             st.subheader(
# #                 "💡 Recommendation"
# #             )


# #             response = get_response(
# #                 language,
# #                 result["risk"]
# #             )


# #             st.info(
# #                 response
# #             )


# #             # Save record

# #             record = {

# #                 "date":
# #                     datetime.now().strftime(
#                         "%Y-%m-%d %H:%M"
#                     ),

#                 "symptoms":
#                     result["symptoms"],

#                 "risk":
#                     result["risk"],

#                 "recommendation":
#                     response
#             }


#             add_health_record(
#                 record
#             )


#             if result["escalation"]:

#                 st.error(
#                     "🚨 PROFESSIONAL ESCALATION "
#                     "RECOMMENDED"
#                 )


#                 st.write(
#                     "Potentially serious symptoms "
#                     "were detected. Please seek "
#                     "urgent professional medical care."
#                 )


# # ==========================================
# # HEALTHCARE
# # ==========================================

# elif page == "🏥 Healthcare":

#     st.header(
#         "🏥 Nearby Healthcare Facilities"
#     )


#     st.write(
#         "Demo healthcare facility locator."
#     )


#     for hospital in hospitals:

#         with st.container():

#             st.subheader(
#                 f"🏥 {hospital['name']}"
#             )


#             st.write(
#                 f"Type: {hospital['type']}"
#             )


#             st.write(
#                 f"Location: {hospital['location']}"
#             )


#             st.write(
#                 f"Distance: {hospital['distance']}"
#             )


#             st.write(
#                 f"Emergency Contact: "
#                 f"{hospital['phone']}"
#             )


#             st.divider()


# # ==========================================
# # APPOINTMENTS
# # ==========================================

# elif page == "📅 Appointments":

#     appointment_page(
#         hospitals
#     )


# # ==========================================
# # MEDICINES
# # ==========================================

# elif page == "💊 Medicine Reminders":

#     medicine_page()


# # ==========================================
# # HEALTH RECORDS
# # ==========================================

# elif page == "📋 Health Records":

#     health_record_page()


# # ==========================================
# # EMERGENCY
# # ==========================================

# elif page == "🚨 Emergency":

#     emergency_page()


# # ==========================================
# # ADMIN
# # ==========================================

# elif page == "👨‍⚕️ Professional Dashboard":

#     admin_page()













# # app.py
# # =============================================================================
# # GRAMINCARE – PREMIUM UI EDITION
# # Stunning glassmorphism, animated gradients, micro-interactions, and 
# # production‑grade visual design – fully compatible with existing modules.
# # =============================================================================

# import streamlit as st
# from database import init_session_state
# from language import get_text, SUPPORTED_LANGUAGES
# from chat_view import render_chat
# from appointment_view import render_appointments
# from medicine_view import render_medicines
# from health_record_view import render_records
# from emergency_view import render_emergency
# from admin_view import render_admin
# from hospitals import get_all_hospitals

# # -----------------------------------------------------------------------------
# # 1. PAGE CONFIG – Must be the first Streamlit command
# # -----------------------------------------------------------------------------
# st.set_page_config(
#     page_title="GraminCare – Accessible Healthcare",
#     page_icon="🏥",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # -----------------------------------------------------------------------------
# # 2. CUSTOM CSS – The "WOW" Factor (Glassmorphism, Animations, Hover FX)
# # -----------------------------------------------------------------------------
# st.markdown("""
# <style>
#     /* ----- GOOGLE FONTS (Inter & Poppins) ----- */
#     @import url('https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400;14..32,600;14..32,700;14..32,800&family=Poppins:wght@400;600;700&display=swap');

#     /* ----- GLOBAL RESET & BASE ----- */
#     .stApp {
#         background: linear-gradient(135deg, #f5f7ff 0%, #eef2ff 50%, #f0f4ff 100%);
#         font-family: 'Inter', sans-serif;
#     }
#     /* Animated floating gradient orb (background accent) */
#     .stApp::before {
#         content: '';
#         position: fixed;
#         top: -30%;
#         right: -20%;
#         width: 700px;
#         height: 700px;
#         background: radial-gradient(circle, rgba(102, 126, 234, 0.15) 0%, rgba(118, 75, 162, 0.05) 70%, transparent 100%);
#         border-radius: 50%;
#         pointer-events: none;
#         z-index: 0;
#         animation: floatOrb 12s ease-in-out infinite alternate;
#     }
#     .stApp::after {
#         content: '';
#         position: fixed;
#         bottom: -20%;
#         left: -15%;
#         width: 600px;
#         height: 600px;
#         background: radial-gradient(circle, rgba(0, 206, 209, 0.12) 0%, rgba(0, 191, 255, 0.04) 70%, transparent 100%);
#         border-radius: 50%;
#         pointer-events: none;
#         z-index: 0;
#         animation: floatOrb 18s ease-in-out infinite alternate-reverse;
#     }
#     @keyframes floatOrb {
#         0% { transform: translate(0, 0) scale(1); }
#         100% { transform: translate(60px, -40px) scale(1.1); }
#     }

#     /* ----- SIDEBAR – Premium Glass with Blur ----- */
#     section[data-testid="stSidebar"] {
#         background: rgba(255, 255, 255, 0.75) !important;
#         backdrop-filter: blur(20px) saturate(180%) !important;
#         -webkit-backdrop-filter: blur(20px) saturate(180%) !important;
#         border-right: 1px solid rgba(255, 255, 255, 0.5);
#         box-shadow: 4px 0 40px rgba(0, 0, 0, 0.04);
#         padding: 1.5rem 0.5rem;
#         z-index: 10;
#     }
#     section[data-testid="stSidebar"] .sidebar-content {
#         background: transparent !important;
#     }
#     /* Sidebar title */
#     section[data-testid="stSidebar"] h1, 
#     section[data-testid="stSidebar"] .css-1d391kg {
#         font-family: 'Poppins', sans-serif;
#         font-weight: 700;
#         font-size: 1.8rem;
#         background: linear-gradient(135deg, #4f46e5, #7c3aed);
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         background-clip: text;
#         letter-spacing: -0.5px;
#         padding-left: 0.5rem;
#         margin-bottom: 0.5rem;
#     }
#     /* Sidebar radio (navigation pills) */
#     section[data-testid="stSidebar"] div[role="radiogroup"] {
#         gap: 6px;
#         padding: 0.5rem 0;
#     }
#     section[data-testid="stSidebar"] div[role="radiogroup"] label {
#         background: transparent;
#         border-radius: 14px;
#         padding: 0.6rem 1rem;
#         transition: all 0.25s ease;
#         font-weight: 500;
#         color: #1e293b;
#         border: 1px solid transparent;
#         cursor: pointer;
#     }
#     section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
#         background: rgba(79, 70, 229, 0.08);
#         border-color: rgba(79, 70, 229, 0.2);
#         transform: translateX(6px);
#         box-shadow: 0 2px 12px rgba(79, 70, 229, 0.06);
#     }
#     section[data-testid="stSidebar"] div[role="radiogroup"] label[data-baseweb="radio"] {
#         background: transparent !important;
#     }
#     section[data-testid="stSidebar"] div[role="radiogroup"] label[data-selected="true"] {
#         background: linear-gradient(135deg, rgba(79, 70, 229, 0.12), rgba(124, 58, 237, 0.10)) !important;
#         border: 1px solid rgba(79, 70, 229, 0.25);
#         box-shadow: 0 4px 14px rgba(79, 70, 229, 0.08);
#         font-weight: 600;
#         color: #4f46e5;
#     }
#     /* Sidebar selectbox (language) */
#     section[data-testid="stSidebar"] .stSelectbox {
#         background: rgba(255, 255, 255, 0.6);
#         backdrop-filter: blur(4px);
#         border-radius: 30px;
#         padding: 0.1rem 0.5rem;
#         border: 1px solid rgba(0,0,0,0.04);
#         transition: 0.2s;
#     }
#     section[data-testid="stSidebar"] .stSelectbox:hover {
#         border-color: #4f46e5;
#         box-shadow: 0 0 0 4px rgba(79, 70, 229, 0.06);
#     }

#     /* ----- MAIN CONTENT – Glass Card Container ----- */
#     .main > div {
#         padding: 0 1.5rem 2rem 1.5rem;
#     }
#     .block-container {
#         padding-top: 2rem !important;
#         padding-bottom: 2rem !important;
#         max-width: 1200px;
#         margin: 0 auto;
#     }

#     /* ----- HEADER & TYPOGRAPHY ----- */
#     .main-header {
#         font-family: 'Poppins', sans-serif;
#         font-size: 3.6rem;
#         font-weight: 800;
#         letter-spacing: -1.5px;
#         background: linear-gradient(135deg, #1e1b4b 0%, #4f46e5 40%, #7c3aed 80%, #a855f7 100%);
#         background-size: 200% 200%;
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         background-clip: text;
#         animation: gradientShift 4s ease-in-out infinite alternate;
#         margin-bottom: 0.1rem;
#         line-height: 1.1;
#     }
#     @keyframes gradientShift {
#         0% { background-position: 0% 50%; }
#         100% { background-position: 100% 50%; }
#     }
#     .main-tagline {
#         font-size: 1.3rem;
#         font-weight: 400;
#         color: #475569;
#         margin-bottom: 1.5rem;
#         letter-spacing: -0.3px;
#         border-left: 4px solid #7c3aed;
#         padding-left: 1rem;
#         background: linear-gradient(90deg, #4f46e5, #8b5cf6);
#         -webkit-background-clip: text;
#         -webkit-text-fill-color: transparent;
#         background-clip: text;
#         font-weight: 500;
#     }
#     /* Disclaimer – premium pill */
#     .disclaimer-box {
#         background: rgba(255, 255, 255, 0.7);
#         backdrop-filter: blur(12px);
#         -webkit-backdrop-filter: blur(12px);
#         border: 1px solid rgba(255, 200, 0, 0.3);
#         border-left: 6px solid #f59e0b;
#         border-radius: 16px;
#         padding: 1rem 1.8rem;
#         margin: 1.5rem 0 2.5rem 0;
#         font-size: 0.95rem;
#         color: #1e293b;
#         box-shadow: 0 8px 32px rgba(0, 0, 0, 0.04);
#         transition: all 0.3s ease;
#     }
#     .disclaimer-box:hover {
#         box-shadow: 0 12px 40px rgba(245, 158, 11, 0.08);
#         transform: scale(1.005);
#     }

#     /* ----- HOME TILES (Grid Cards) ----- */
#     .home-grid {
#         display: grid;
#         grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
#         gap: 1.25rem;
#         margin: 2rem 0 1.5rem 0;
#     }
#     .home-tile {
#         background: rgba(255, 255, 255, 0.65);
#         backdrop-filter: blur(16px) saturate(180%);
#         -webkit-backdrop-filter: blur(16px) saturate(180%);
#         border: 1px solid rgba(255, 255, 255, 0.6);
#         border-radius: 28px;
#         padding: 1.8rem 0.5rem;
#         text-align: center;
#         transition: all 0.35s cubic-bezier(0.15, 0.75, 0.48, 1);
#         box-shadow: 0 4px 20px rgba(0, 0, 0, 0.02);
#         cursor: default;
#         min-height: 140px;
#         display: flex;
#         flex-direction: column;
#         justify-content: center;
#         align-items: center;
#     }
#     .home-tile:hover {
#         transform: translateY(-8px) scale(1.02);
#         box-shadow: 0 24px 60px rgba(79, 70, 229, 0.12);
#         border-color: rgba(79, 70, 229, 0.2);
#         background: rgba(255, 255, 255, 0.85);
#         backdrop-filter: blur(20px);
#     }
#     .home-tile .icon {
#         font-size: 2.6rem;
#         margin-bottom: 0.4rem;
#         display: block;
#         transition: transform 0.3s ease;
#     }
#     .home-tile:hover .icon {
#         transform: scale(1.15) rotate(-4deg);
#     }
#     .home-tile .label {
#         font-weight: 600;
#         font-size: 1rem;
#         color: #1e293b;
#         letter-spacing: -0.3px;
#         transition: color 0.3s ease;
#     }
#     .home-tile:hover .label {
#         color: #4f46e5;
#     }
#     .home-tile .sub-label {
#         font-size: 0.75rem;
#         color: #94a3b8;
#         margin-top: 0.2rem;
#     }
#     /* Emergency tile special */
#     .home-tile.emergency {
#         background: rgba(239, 68, 68, 0.08);
#         border-color: rgba(239, 68, 68, 0.2);
#         animation: pulseGlow 2.5s ease-in-out infinite;
#     }
#     .home-tile.emergency:hover {
#         background: rgba(239, 68, 68, 0.15);
#         border-color: #ef4444;
#         box-shadow: 0 24px 60px rgba(239, 68, 68, 0.15);
#     }
#     .home-tile.emergency .label {
#         color: #dc2626;
#     }
#     @keyframes pulseGlow {
#         0% { box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.1); }
#         50% { box-shadow: 0 0 0 12px rgba(239, 68, 68, 0.02); }
#         100% { box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.1); }
#     }

#     /* ----- STREAMLIT BUTTON OVERRIDES (for tiles) ----- */
#     /* Make Streamlit buttons inside tiles transparent and full size */
#     .home-tile .stButton > button {
#         background: transparent !important;
#         border: none !important;
#         box-shadow: none !important;
#         padding: 0 !important;
#         margin: 0 !important;
#         width: 100% !important;
#         height: 100% !important;
#         min-height: 140px !important;
#         font-size: 0 !important;  /* hide default text, we show custom HTML */
#         color: transparent !important;
#         position: absolute;
#         top: 0;
#         left: 0;
#         z-index: 2;
#         cursor: pointer;
#         border-radius: 28px !important;
#         transition: none !important;
#     }
#     /* Actually, let's not hide text, let's use st.button natively but style it beautifully */
#     /* Better approach: Use columns and custom st.button with use_container_width */
#     /* We'll adjust the button style globally */
#     div[data-testid="stButton"] button {
#         background: transparent !important;
#         border: none !important;
#         box-shadow: none !important;
#         padding: 0 !important;
#         color: inherit !important;
#         font-weight: inherit !important;
#         font-size: inherit !important;
#         width: 100%;
#         height: 100%;
#         transition: none !important;
#     }
#     div[data-testid="stButton"] {
#         width: 100%;
#         height: 100%;
#     }
#     /* But we need to ensure the tile content shows. We'll use the tile div to hold icon + label, 
#        and place the button inside it. Since Streamlit button creates its own div, we'll wrap it.
#        Actually, for simplicity and reliability, I'll use st.markdown with custom HTML + JavaScript
#        to navigate, BUT Streamlit doesn't allow JS onclick easily.
       
#        The safest, most reliable way in Streamlit for navigation is st.button with 
#        use_container_width=True. We'll style the containing div to look like a tile, 
#        and the button inside will be transparent but take full space.
#     */

#     /* Let's style the tile container manually in the Python code using columns and container */
#     /* We'll wrap st.button in a container with the tile class */
#     /* Since st.button injects its own div, we can use a workaround: 
#        put the button inside a column, and style the column as the tile. */
#     .stColumn {
#         transition: all 0.3s cubic-bezier(0.15, 0.75, 0.48, 1);
#         border-radius: 28px;
#         background: rgba(255, 255, 255, 0.65);
#         backdrop-filter: blur(16px);
#         border: 1px solid rgba(255, 255, 255, 0.6);
#         padding: 0.5rem;
#         box-shadow: 0 4px 20px rgba(0, 0, 0, 0.02);
#         min-height: 140px;
#         display: flex;
#         flex-direction: column;
#         justify-content: center;
#         align-items: center;
#         text-align: center;
#     }
#     .stColumn:hover {
#         transform: translateY(-8px) scale(1.02);
#         box-shadow: 0 24px 60px rgba(79, 70, 229, 0.12);
#         border-color: rgba(79, 70, 229, 0.2);
#         background: rgba(255, 255, 255, 0.85);
#     }
#     .stColumn .icon {
#         font-size: 2.6rem;
#         margin-bottom: 0.4rem;
#         display: block;
#         transition: transform 0.3s ease;
#         pointer-events: none;
#     }
#     .stColumn:hover .icon {
#         transform: scale(1.15) rotate(-4deg);
#     }
#     .stColumn .label {
#         font-weight: 600;
#         font-size: 1rem;
#         color: #1e293b;
#         letter-spacing: -0.3px;
#         transition: color 0.3s ease;
#         pointer-events: none;
#     }
#     .stColumn:hover .label {
#         color: #4f46e5;
#     }
#     .stColumn .sub-label {
#         font-size: 0.75rem;
#         color: #94a3b8;
#         margin-top: 0.2rem;
#         pointer-events: none;
#     }
#     .stColumn.emergency-tile {
#         background: rgba(239, 68, 68, 0.08);
#         border-color: rgba(239, 68, 68, 0.2);
#         animation: pulseGlow 2.5s ease-in-out infinite;
#     }
#     .stColumn.emergency-tile:hover {
#         background: rgba(239, 68, 68, 0.15);
#         border-color: #ef4444;
#         box-shadow: 0 24px 60px rgba(239, 68, 68, 0.15);
#     }
#     .stColumn.emergency-tile .label {
#         color: #dc2626;
#     }
#     /* Hide the default button text and make it cover the tile */
#     .stColumn div[data-testid="stButton"] {
#         position: absolute;
#         top: 0;
#         left: 0;
#         width: 100%;
#         height: 100%;
#         opacity: 0;
#         z-index: 5;
#     }
#     .stColumn div[data-testid="stButton"] button {
#         width: 100% !important;
#         height: 100% !important;
#         min-height: 140px !important;
#         background: transparent !important;
#         border: none !important;
#         box-shadow: none !important;
#         cursor: pointer;
#         padding: 0 !important;
#         margin: 0 !important;
#         border-radius: 28px !important;
#     }
#     /* Position relative for absolute button */
#     .stColumn {
#         position: relative;
#     }

#     /* ----- ADMIN & OTHER VIEW CARDS ----- */
#     .glass-card {
#         background: rgba(255, 255, 255, 0.6);
#         backdrop-filter: blur(12px);
#         -webkit-backdrop-filter: blur(12px);
#         border: 1px solid rgba(255, 255, 255, 0.5);
#         border-radius: 24px;
#         padding: 1.5rem;
#         margin: 1rem 0;
#         box-shadow: 0 8px 32px rgba(0, 0, 0, 0.03);
#         transition: all 0.3s ease;
#     }
#     .glass-card:hover {
#         box-shadow: 0 16px 48px rgba(0, 0, 0, 0.05);
#         border-color: rgba(79, 70, 229, 0.15);
#     }

#     /* ----- RESPONSIVE FINE-TUNE ----- */
#     @media (max-width: 768px) {
#         .main-header {
#             font-size: 2.4rem;
#         }
#         .main-tagline {
#             font-size: 1rem;
#         }
#         .home-grid {
#             grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
#             gap: 0.8rem;
#         }
#         .stColumn {
#             min-height: 100px;
#         }
#         .stColumn .icon {
#             font-size: 2rem;
#         }
#         .stColumn .label {
#             font-size: 0.85rem;
#         }
#     }

#     /* ----- SCROLLBAR ----- */
#     ::-webkit-scrollbar {
#         width: 6px;
#     }
#     ::-webkit-scrollbar-track {
#         background: rgba(0,0,0,0.02);
#     }
#     ::-webkit-scrollbar-thumb {
#         background: #c4b5fd;
#         border-radius: 30px;
#     }
#     ::-webkit-scrollbar-thumb:hover {
#         background: #a78bfa;
#     }

#     /* fix for chat input */
#     .stChatInput > div {
#         border-radius: 30px !important;
#         border: 1px solid rgba(0,0,0,0.05) !important;
#         box-shadow: 0 2px 12px rgba(0,0,0,0.02) !important;
#         transition: 0.3s;
#     }
#     .stChatInput > div:focus-within {
#         border-color: #7c3aed !important;
#         box-shadow: 0 0 0 4px rgba(124, 58, 237, 0.08) !important;
#     }

#     /* metric cards in admin */
#     .metric-card {
#         background: white;
#         border-radius: 20px;
#         padding: 1rem 0.5rem;
#         text-align: center;
#         box-shadow: 0 4px 12px rgba(0,0,0,0.02);
#         border: 1px solid rgba(0,0,0,0.02);
#         transition: 0.3s;
#     }
#     .metric-card:hover {
#         transform: translateY(-2px);
#         box-shadow: 0 12px 28px rgba(0,0,0,0.04);
#     }
# </style>
# """, unsafe_allow_html=True)

# # -----------------------------------------------------------------------------
# # 3. INIT SESSION STATE
# # -----------------------------------------------------------------------------
# init_session_state()

# # -----------------------------------------------------------------------------
# # 4. SIDEBAR – LANGUAGE SELECTOR & NAVIGATION
# # -----------------------------------------------------------------------------
# lang = st.sidebar.selectbox(
#     "🌐 " + "Language",
#     options=list(SUPPORTED_LANGUAGES.keys()),
#     format_func=lambda x: SUPPORTED_LANGUAGES[x],
#     index=list(SUPPORTED_LANGUAGES.keys()).index(st.session_state.language),
#     key="lang_selector"
# )
# st.session_state.language = lang

# # # Helper for translations
# # T = lambda k: get_text(lang, k)

# # # Sidebar Title (styled via CSS)
# # st.sidebar.markdown(f"<h1 style='font-size:1.8rem; margin-top:0;'>🏥 GraminCare</h1>", unsafe_allow_html=True)
# # st.sidebar.markdown("---")

# # # Navigation dictionary
# # pages = {
# #     "Home": T("nav_home"),
# #     "Consult": T("nav_consult"),
# #     "Hospitals": T("nav_hospitals"),
# #     "Appointment": T("nav_appointment"),
# #     "Medicines": T("nav_medicines"),
# #     "Records": T("nav_records"),
# #     "Emergency": T("nav_emergency"),
# #     "Admin": T("nav_admin")
# # }

# # # Sidebar Radio Navigation (styled via CSS)
# # page_display = st.sidebar.radio("", list(pages.values()), index=0)
# # page_map = {v: k for k, v in pages.items()}
# # selected = page_map[page_display]

# # # Footer in sidebar
# # st.sidebar.markdown("---")
# # st.sidebar.caption("❤️ Made for rural communities")

# # # -----------------------------------------------------------------------------
# # # 5. PAGE ROUTING & RENDERING
# # # -----------------------------------------------------------------------------

# # # --- HOME PAGE (Stunning Grid Layout) ---
# # if selected == "Home":
# #     # Header
# #     st.markdown('<div class="main-header">GraminCare</div>', unsafe_allow_html=True)
# #     st.markdown(f'<div class="main-tagline">{T("tagline")}</div>', unsafe_allow_html=True)
# #     st.markdown(f'<div class="disclaimer-box">⚠️ {T("disclaimer")}</div>', unsafe_allow_html=True)

# #     # Grid of tiles using columns
# #     col1, col2, col3 = st.columns(3)
# #     with col1:
# #         with st.container():
# #             st.markdown("""
# #             <div class="stColumn">
# #                 <span class="icon">💬</span>
# #                 <span class="label">Start Consultation</span>
# #                 <span class="sub-label">Ask about symptoms</span>
# #             </div>
# #             """, unsafe_allow_html=True)
# #             if st.button("", key="nav_consult", use_container_width=True):
# #                 st.session_state.page = "Consult"
# #                 st.rerun()
# #     with col2:
# #         with st.container():
# #             st.markdown("""
# #             <div class="stColumn">
# #                 <span class="icon">🏥</span>
# #                 <span class="label">Find Healthcare</span>
# #                 <span class="sub-label">Nearby facilities</span>
# #             </div>
# #             """, unsafe_allow_html=True)
# #             if st.button("", key="nav_hospitals", use_container_width=True):
# #                 st.session_state.page = "Hospitals"
# #                 st.rerun()
# #     with col3:
# #         with st.container():
# #             st.markdown("""
# #             <div class="stColumn">
# #                 <span class="icon">📅</span>
# #                 <span class="label">Request Appointment</span>
# #                 <span class="sub-label">Book a visit</span>
# #             </div>
# #             """, unsafe_allow_html=True)
# #             if st.button("", key="nav_appointment", use_container_width=True):
# #                 st.session_state.page = "Appointment"
# #                 st.rerun()

# #     col4, col5, col6 = st.columns(3)
# #     with col4:
# #         with st.container():
# #             st.markdown("""
# #             <div class="stColumn">
# #                 <span class="icon">💊</span>
# #                 <span class="label">Medicine Reminders</span>
# #                 <span class="sub-label">Track your meds</span>
# #             </div>
# #             """, unsafe_allow_html=True)
# #             if st.button("", key="nav_medicines", use_container_width=True):
# #                 st.session_state.page = "Medicines"
# #                 st.rerun()
# #     with col5:
# #         with st.container():
# #             st.markdown("""
# #             <div class="stColumn">
# #                 <span class="icon">📋</span>
# #                 <span class="label">Health Records</span>
# #                 <span class="sub-label">Your history</span>
# #             </div>
# #             """, unsafe_allow_html=True)
# #             if st.button("", key="nav_records", use_container_width=True):
# #                 st.session_state.page = "Records"
# #                 st.rerun()
# #     with col6:
# #         with st.container():
# #             st.markdown("""
# #             <div class="stColumn emergency-tile">
# #                 <span class="icon">🚨</span>
# #                 <span class="label">Emergency Help</span>
# #                 <span class="sub-label">Call 112</span>
# #             </div>
# #             """, unsafe_allow_html=True)
# #             if st.button("", key="nav_emergency", use_container_width=True):
# #                 st.session_state.page = "Emergency"
# #                 st.rerun()

# #     # Admin tile (full width)
# #     st.markdown("---")
# #     col_admin = st.columns([1, 4, 1])[1]
# #     with col_admin:
# #         with st.container():
# #             st.markdown("""
# #             <div class="stColumn" style="min-height:80px; background: rgba(79,70,229,0.04); border-color: rgba(79,70,229,0.1);">
# #                 <span class="icon" style="font-size:2rem;">📊</span>
# #                 <span class="label" style="font-weight:600;">Professional Dashboard</span>
# #                 <span class="sub-label">Review escalated cases &amp; analytics</span>
# #             </div>
# #             """, unsafe_allow_html=True)
# #             if st.button("", key="nav_admin", use_container_width=True):
# #                 st.session_state.page = "Admin"
# #                 st.rerun()

# # # --- OTHER PAGES (render existing modules) ---
# # elif selected == "Consult":
# #     render_chat(lang)
# # elif selected == "Hospitals":
# #     st.header(T("hospital_title"))
# #     st.caption(T("hospital_demo_label"))
# #     hospitals = get_all_hospitals()
# #     for h in hospitals:
# #         st.markdown(
# #             f"""
# #             <div class="glass-card">
# #                 <b>{h['name']}</b> – {h['type']}<br>
# #                 📍 {h['location']} – {h['distance_km']} km<br>
# #                 📞 {h['phone']}<br>
# #                 🛠️ {', '.join(h['services'])}<br>
# #                 {'🚨 Emergency available' if h['emergency'] else ''}
# #             </div>
# #             """,
# #             unsafe_allow_html=True
# #         )
# # elif selected == "Appointment":
# #     render_appointments(lang)
# # elif selected == "Medicines":
# #     render_medicines(lang)
# # elif selected == "Records":
# #     render_records(lang)
# # elif selected == "Emergency":
# #     render_emergency(lang)
# # elif selected == "Admin":
# #     render_admin(lang)

# # # Handle session_state.page redirects if set by tiles (for immediate rerun)
# # if hasattr(st.session_state, "page") and st.session_state.page:
# #     # force rerun to switch page (used by home tiles)
# #     pass


# # app.py
# # =============================================================================
# # GRAMINCARE – CLEAN & RELIABLE UI
# # Simple cards, clear hierarchy, excellent visibility, and smooth hover effects.
# # =============================================================================

# import streamlit as st
# from database import init_session_state
# from language import get_text, SUPPORTED_LANGUAGES
# from chat_view import render_chat
# from appointment_view import render_appointments
# from medicine_view import render_medicines
# from health_record_view import render_records
# from emergency_view import render_emergency
# from admin_view import render_admin
# from hospitals import get_all_hospitals

# # -----------------------------------------------------------------------------
# # 1. PAGE CONFIG
# # -----------------------------------------------------------------------------
# st.set_page_config(
#     page_title="GraminCare – Accessible Healthcare",
#     page_icon="🏥",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # -----------------------------------------------------------------------------
# # 2. CUSTOM CSS – CLEAN, MODERN, AND ALWAYS VISIBLE
# # -----------------------------------------------------------------------------
# st.markdown("""
# <style>
#     /* ----- BASE ----- */
#     .stApp {
#         background: #f8faff;
#         font-family: 'Segoe UI', Roboto, sans-serif;
#     }

#     /* ----- SIDEBAR – light, clean ----- */
#     section[data-testid="stSidebar"] {
#         background: #ffffff !important;
#         border-right: 1px solid #e8ecf4;
#         padding: 1.5rem 0.8rem;
#         box-shadow: 2px 0 12px rgba(0,0,0,0.02);
#     }
#     section[data-testid="stSidebar"] h1 {
#         font-size: 1.8rem;
#         font-weight: 700;
#         color: #1e3c72;
#         margin-bottom: 0.3rem;
#     }
#     section[data-testid="stSidebar"] .stRadio > div {
#         gap: 0.2rem;
#     }
#     section[data-testid="stSidebar"] .stRadio label {
#         background: transparent;
#         border-radius: 10px;
#         padding: 0.6rem 1rem;
#         transition: 0.2s;
#         font-weight: 500;
#         color: #2c3e50;
#         cursor: pointer;
#         border: 1px solid transparent;
#     }
#     section[data-testid="stSidebar"] .stRadio label:hover {
#         background: #f0f4fe;
#         border-color: #b8cbf0;
#     }
#     section[data-testid="stSidebar"] .stRadio label[data-selected="true"] {
#         background: #e6edfc;
#         border-color: #4a6fa5;
#         font-weight: 600;
#         color: #1e3c72;
#     }

#     /* ----- MAIN HEADER ----- */
#     .main-header {
#         font-size: 2.8rem;
#         font-weight: 700;
#         color: #1e3c72;
#         margin-bottom: 0.1rem;
#         letter-spacing: -0.5px;
#     }
#     .main-tagline {
#         font-size: 1.2rem;
#         color: #4a6fa5;
#         margin-bottom: 1.2rem;
#         border-left: 4px solid #4a6fa5;
#         padding-left: 1rem;
#     }
#     .disclaimer-box {
#         background: #fff9e6;
#         border-left: 6px solid #f5b042;
#         padding: 0.8rem 1.5rem;
#         border-radius: 8px;
#         margin: 1rem 0 2rem 0;
#         font-size: 0.95rem;
#         color: #4a3f2c;
#         box-shadow: 0 2px 8px rgba(0,0,0,0.02);
#     }

#     /* ----- HOME GRID – cards with clear visibility ----- */
#     .home-grid {
#         display: grid;
#         grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
#         gap: 1.2rem;
#         margin: 1.5rem 0;
#     }
#     .home-card {
#         background: white;
#         border-radius: 20px;
#         padding: 1.5rem 0.8rem;
#         text-align: center;
#         box-shadow: 0 4px 16px rgba(0,0,0,0.04);
#         border: 1px solid #eef2f7;
#         transition: all 0.25s ease;
#         cursor: pointer;
#         min-height: 140px;
#         display: flex;
#         flex-direction: column;
#         justify-content: center;
#         align-items: center;
#     }
#     .home-card:hover {
#         transform: translateY(-6px);
#         box-shadow: 0 12px 32px rgba(74, 111, 165, 0.10);
#         border-color: #b8cbf0;
#         background: #fafcff;
#     }
#     .home-card .icon {
#         font-size: 2.6rem;
#         margin-bottom: 0.3rem;
#     }
#     .home-card .label {
#         font-weight: 600;
#         font-size: 1rem;
#         color: #1e3c72;
#     }
#     .home-card .sub-label {
#         font-size: 0.75rem;
#         color: #7a8ca5;
#         margin-top: 0.2rem;
#     }
#     .home-card.emergency {
#         background: #fff5f5;
#         border-color: #fcc;
#     }
#     .home-card.emergency:hover {
#         background: #ffe8e8;
#         border-color: #e66;
#         box-shadow: 0 12px 32px rgba(200, 50, 50, 0.12);
#     }
#     .home-card.emergency .label {
#         color: #b33;
#     }

#     /* ----- BUTTONS (for cards) ----- */
#     .home-card .stButton > button {
#         background: transparent !important;
#         border: none !important;
#         box-shadow: none !important;
#         padding: 0 !important;
#         margin: 0 !important;
#         width: 100% !important;
#         height: 100% !important;
#         min-height: 140px !important;
#         color: transparent !important;
#         position: absolute;
#         top: 0;
#         left: 0;
#         border-radius: 20px !important;
#         cursor: pointer;
#         z-index: 2;
#     }
#     .home-card {
#         position: relative;
#     }
#     /* We'll use columns and st.button with empty label, but we need to hide the button text */
#     /* We'll rely on the card content and place the button inside with use_container_width */
#     /* For simplicity, we can use st.button and let it show its own text, but we want it hidden */
#     /* A simpler approach: use st.link_button or just handle navigation via st.session_state */
#     /* Let's simplify: use st.button with custom label and let it appear as the card */
#     /* Actually, we'll not hide the button; we'll style the button to look like the card */
#     /* We'll use columns and style the button as a tile */
#     /* Better: use st.markdown with HTML and JavaScript? Not allowed in Streamlit. */
#     /* The easiest reliable way: just use st.button and style it to be the card */
#     /* We'll assign a class to the button container */
#     div[data-testid="stButton"] > button {
#         background: white !important;
#         border: 1px solid #eef2f7 !important;
#         border-radius: 20px !important;
#         padding: 1.5rem 0.8rem !important;
#         box-shadow: 0 4px 16px rgba(0,0,0,0.04) !important;
#         transition: all 0.25s ease !important;
#         color: #1e3c72 !important;
#         font-weight: 600 !important;
#         font-size: 1rem !important;
#         width: 100% !important;
#         min-height: 140px !important;
#         display: flex !important;
#         flex-direction: column !important;
#         align-items: center !important;
#         justify-content: center !important;
#         line-height: 1.4 !important;
#     }
#     div[data-testid="stButton"] > button:hover {
#         transform: translateY(-6px) !important;
#         box-shadow: 0 12px 32px rgba(74, 111, 165, 0.10) !important;
#         border-color: #b8cbf0 !important;
#         background: #fafcff !important;
#     }
#     /* Emergency button */
#     .emergency-btn > button {
#         background: #fff5f5 !important;
#         border-color: #fcc !important;
#         color: #b33 !important;
#     }
#     .emergency-btn > button:hover {
#         background: #ffe8e8 !important;
#         border-color: #e66 !important;
#         box-shadow: 0 12px 32px rgba(200, 50, 50, 0.12) !important;
#     }

#     /* ----- GLASS CARDS (for other pages) ----- */
#     .glass-card {
#         background: white;
#         border-radius: 16px;
#         padding: 1.2rem 1.5rem;
#         margin: 0.8rem 0;
#         border: 1px solid #eef2f7;
#         box-shadow: 0 2px 12px rgba(0,0,0,0.02);
#         transition: 0.2s;
#     }
#     .glass-card:hover {
#         border-color: #d0dcec;
#         box-shadow: 0 4px 20px rgba(0,0,0,0.03);
#     }

#     /* ----- ADMIN METRICS ----- */
#     .metric-box {
#         background: white;
#         border-radius: 14px;
#         padding: 0.8rem 0.5rem;
#         text-align: center;
#         border: 1px solid #eef2f7;
#         box-shadow: 0 2px 8px rgba(0,0,0,0.02);
#     }
#     .metric-box .value {
#         font-size: 2rem;
#         font-weight: 700;
#     }

#     /* ----- RESPONSIVE ----- */
#     @media (max-width: 768px) {
#         .main-header { font-size: 2rem; }
#         div[data-testid="stButton"] > button { min-height: 100px; padding: 1rem 0.5rem; }
#     }

#     /* ----- CHAT INPUT ----- */
#     .stChatInput > div {
#         border-radius: 30px !important;
#         border: 1px solid #d0dcec !important;
#         box-shadow: none !important;
#     }
#     .stChatInput > div:focus-within {
#         border-color: #4a6fa5 !important;
#         box-shadow: 0 0 0 3px rgba(74,111,165,0.1) !important;
#     }

#     /* SIDEBAR SELECT */
#     section[data-testid="stSidebar"] .stSelectbox > div {
#         border-radius: 20px;
#         border: 1px solid #e8ecf4;
#         background: white;
#     }
# </style>
# """, unsafe_allow_html=True)

# # -----------------------------------------------------------------------------
# # 3. INIT SESSION STATE
# # -----------------------------------------------------------------------------
# init_session_state()

# # -----------------------------------------------------------------------------
# # 4. SIDEBAR – LANGUAGE & NAVIGATION
# # -----------------------------------------------------------------------------
# lang = st.sidebar.selectbox(
#     "🌐 Language",
#     options=list(SUPPORTED_LANGUAGES.keys()),
#     format_func=lambda x: SUPPORTED_LANGUAGES[x],
#     index=list(SUPPORTED_LANGUAGES.keys()).index(st.session_state.language),
#     key="lang_selector"
# )
# st.session_state.language = lang

# T = lambda k: get_text(lang, k)

# st.sidebar.markdown(f"<h1>🏥 GraminCare</h1>", unsafe_allow_html=True)
# st.sidebar.markdown("---")

# pages = {
#     "Home": T("nav_home"),
#     "Consult": T("nav_consult"),
#     "Hospitals": T("nav_hospitals"),
#     "Appointment": T("nav_appointment"),
#     "Medicines": T("nav_medicines"),
#     "Records": T("nav_records"),
#     "Emergency": T("nav_emergency"),
#     "Admin": T("nav_admin")
# }

# page_display = st.sidebar.radio("", list(pages.values()), index=0)
# page_map = {v: k for k, v in pages.items()}
# selected = page_map[page_display]

# st.sidebar.markdown("---")
# st.sidebar.caption("❤️ Made for rural communities")

# # -----------------------------------------------------------------------------
# # 5. PAGE ROUTING
# # -----------------------------------------------------------------------------

# # if selected == "Home":
# #     st.markdown(f'<div class="main-header">GraminCare</div>', unsafe_allow_html=True)
# #     st.markdown(f'<div class="main-tagline">{T("tagline")}</div>', unsafe_allow_html=True)
# #     st.markdown(f'<div class="disclaimer-box">⚠️ {T("disclaimer")}</div>', unsafe_allow_html=True)

# #     # Grid of buttons (styled as cards)
# #     col1, col2, col3 = st.columns(3)
# #     with col1:
# #         if st.button("💬\n" + T("nav_consult"), use_container_width=True):
# #             st.session_state.page = "Consult"
# #             st.rerun()
# #     with col2:
# #         if st.button("🏥\n" + T("nav_hospitals"), use_container_width=True):
# #             st.session_state.page = "Hospitals"
# #             st.rerun()
# #     with col3:
# #         if st.button("📅\n" + T("nav_appointment"), use_container_width=True):
# #             st.session_state.page = "Appointment"
# #             st.rerun()

# #     col4, col5, col6 = st.columns(3)
# #     with col4:
# #         if st.button("💊\n" + T("nav_medicines"), use_container_width=True):
# #             st.session_state.page = "Medicines"
# #             st.rerun()
# #     with col5:
# #         if st.button("📋\n" + T("nav_records"), use_container_width=True):
# #             st.session_state.page = "Records"
# #             st.rerun()
# #     with col6:
# #         # Emergency button with special class
# #         st.markdown('<div class="emergency-btn">', unsafe_allow_html=True)
# #         if st.button("🚨\n" + T("nav_emergency"), use_container_width=True):
# #             st.session_state.page = "Emergency"
# #             st.rerun()
# #         st.markdown('</div>', unsafe_allow_html=True)

# #     st.markdown("---")
# #     col_admin = st.columns([1, 2, 1])[1]
# #     with col_admin:
# #         if st.button("📊 " + T("nav_admin"), use_container_width=True):
# #             st.session_state.page = "Admin"
# #             st.rerun()

# # elif selected == "Consult":
# #     render_chat(lang)
# # elif selected == "Hospitals":
# #     st.header(T("hospital_title"))
# #     st.caption(T("hospital_demo_label"))
# #     hospitals = get_all_hospitals()
# #     for h in hospitals:
# #         st.markdown(
# #             f"""
# #             <div class="glass-card">
# #                 <b>{h['name']}</b> – {h['type']}<br>
# #                 📍 {h['location']} – {h['distance_km']} km<br>
# #                 📞 {h['phone']}<br>
# #                 🛠️ {', '.join(h['services'])}<br>
# #                 {'🚨 Emergency available' if h['emergency'] else ''}
# #             </div>
# #             """,
# #             unsafe_allow_html=True
# #         )
# # elif selected == "Appointment":
# #     render_appointments(lang)
# # elif selected == "Medicines":
# #     render_medicines(lang)
# # elif selected == "Records":
# #     render_records(lang)
# # elif selected == "Emergency":
# #     render_emergency(lang)
# # elif selected == "Admin":
# #     render_admin(lang)

# # # Handle page redirect if set by home buttons
# # if hasattr(st.session_state, "page") and st.session_state.page:
# #     # We use rerun already, so this is just a backup
# #     pass










# # app.py
# # =============================================================================
# # GRAMINCARE – CLEAN & RELIABLE UI
# # Simple cards, clear hierarchy, excellent visibility, and smooth hover effects.
# # =============================================================================

# import streamlit as st
# from database import init_session_state
# from language import get_text, SUPPORTED_LANGUAGES
# from chat_view import render_chat
# from appointment_view import render_appointments
# from medicine_view import render_medicines
# from health_record_view import render_records
# from emergency_view import render_emergency
# from admin_view import render_admin
# from hospitals import get_all_hospitals

# # -----------------------------------------------------------------------------
# # 1. PAGE CONFIG
# # -----------------------------------------------------------------------------
# st.set_page_config(
#     page_title="GraminCare – Accessible Healthcare",
#     page_icon="🏥",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # -----------------------------------------------------------------------------
# # 2. CUSTOM CSS – CLEAN, MODERN, AND ALWAYS VISIBLE
# # -----------------------------------------------------------------------------
# st.markdown("""
# <style>
#     /* ----- BASE ----- */
#     .stApp {
#         background: #f8faff;
#         font-family: 'Segoe UI', Roboto, sans-serif;
#     }

#     /* ----- SIDEBAR – light, clean ----- */
#     section[data-testid="stSidebar"] {
#         background: #ffffff !important;
#         border-right: 1px solid #e8ecf4;
#         padding: 1.5rem 0.8rem;
#         box-shadow: 2px 0 12px rgba(0,0,0,0.02);
#     }
#     section[data-testid="stSidebar"] h1 {
#         font-size: 1.8rem;
#         font-weight: 700;
#         color: #1e3c72;
#         margin-bottom: 0.3rem;
#     }
#     section[data-testid="stSidebar"] .stRadio > div {
#         gap: 0.2rem;
#     }
#     section[data-testid="stSidebar"] .stRadio label {
#         background: transparent;
#         border-radius: 10px;
#         padding: 0.6rem 1rem;
#         transition: 0.2s;
#         font-weight: 500;
#         color: #2c3e50;
#         cursor: pointer;
#         border: 1px solid transparent;
#     }
#     section[data-testid="stSidebar"] .stRadio label:hover {
#         background: #f0f4fe;
#         border-color: #b8cbf0;
#     }
#     section[data-testid="stSidebar"] .stRadio label[data-selected="true"] {
#         background: #e6edfc;
#         border-color: #4a6fa5;
#         font-weight: 600;
#         color: #1e3c72;
#     }

#     /* ----- MAIN HEADER ----- */
#     .main-header {
#         font-size: 2.8rem;
#         font-weight: 700;
#         color: #1e3c72;
#         margin-bottom: 0.1rem;
#         letter-spacing: -0.5px;
#     }
#     .main-tagline {
#         font-size: 1.2rem;
#         color: #4a6fa5;
#         margin-bottom: 1.2rem;
#         border-left: 4px solid #4a6fa5;
#         padding-left: 1rem;
#     }
#     .disclaimer-box {
#         background: #fff9e6;
#         border-left: 6px solid #f5b042;
#         padding: 0.8rem 1.5rem;
#         border-radius: 8px;
#         margin: 1rem 0 2rem 0;
#         font-size: 0.95rem;
#         color: #4a3f2c;
#         box-shadow: 0 2px 8px rgba(0,0,0,0.02);
#     }

#     /* ----- HOME GRID – cards with clear visibility ----- */
#     .home-grid {
#         display: grid;
#         grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
#         gap: 1.2rem;
#         margin: 1.5rem 0;
#     }
#     .home-card {
#         background: white;
#         border-radius: 20px;
#         padding: 1.5rem 0.8rem;
#         text-align: center;
#         box-shadow: 0 4px 16px rgba(0,0,0,0.04);
#         border: 1px solid #eef2f7;
#         transition: all 0.25s ease;
#         cursor: pointer;
#         min-height: 140px;
#         display: flex;
#         flex-direction: column;
#         justify-content: center;
#         align-items: center;
#     }
#     .home-card:hover {
#         transform: translateY(-6px);
#         box-shadow: 0 12px 32px rgba(74, 111, 165, 0.10);
#         border-color: #b8cbf0;
#         background: #fafcff;
#     }
#     .home-card .icon {
#         font-size: 2.6rem;
#         margin-bottom: 0.3rem;
#     }
#     .home-card .label {
#         font-weight: 600;
#         font-size: 1rem;
#         color: #1e3c72;
#     }
#     .home-card .sub-label {
#         font-size: 0.75rem;
#         color: #7a8ca5;
#         margin-top: 0.2rem;
#     }
#     .home-card.emergency {
#         background: #fff5f5;
#         border-color: #fcc;
#     }
#     .home-card.emergency:hover {
#         background: #ffe8e8;
#         border-color: #e66;
#         box-shadow: 0 12px 32px rgba(200, 50, 50, 0.12);
#     }
#     .home-card.emergency .label {
#         color: #b33;
#     }

#     /* ----- BUTTONS (for cards) ----- */
#     .home-card .stButton > button {
#         background: transparent !important;
#         border: none !important;
#         box-shadow: none !important;
#         padding: 0 !important;
#         margin: 0 !important;
#         width: 100% !important;
#         height: 100% !important;
#         min-height: 140px !important;
#         color: transparent !important;
#         position: absolute;
#         top: 0;
#         left: 0;
#         border-radius: 20px !important;
#         cursor: pointer;
#         z-index: 2;
#     }
#     .home-card {
#         position: relative;
#     }
#     /* We'll use columns and st.button with empty label, but we need to hide the button text */
#     /* We'll rely on the card content and place the button inside with use_container_width */
#     /* For simplicity, we can use st.button and let it show its own text, but we want it hidden */
#     /* A simpler approach: use st.link_button or just handle navigation via st.session_state */
#     /* Let's simplify: use st.button with custom label and let it appear as the card */
#     /* Actually, we'll not hide the button; we'll style the button to look like the card */
#     /* We'll use columns and style the button as a tile */
#     /* Better: use st.markdown with HTML and JavaScript? Not allowed in Streamlit. */
#     /* The easiest reliable way: just use st.button and style it to be the card */
#     /* We'll assign a class to the button container */
#     div[data-testid="stButton"] > button {
#         background: white !important;
#         border: 1px solid #eef2f7 !important;
#         border-radius: 20px !important;
#         padding: 1.5rem 0.8rem !important;
#         box-shadow: 0 4px 16px rgba(0,0,0,0.04) !important;
#         transition: all 0.25s ease !important;
#         color: #1e3c72 !important;
#         font-weight: 600 !important;
#         font-size: 1rem !important;
#         width: 100% !important;
#         min-height: 140px !important;
#         display: flex !important;
#         flex-direction: column !important;
#         align-items: center !important;
#         justify-content: center !important;
#         line-height: 1.4 !important;
#     }
#     div[data-testid="stButton"] > button:hover {
#         transform: translateY(-6px) !important;
#         box-shadow: 0 12px 32px rgba(74, 111, 165, 0.10) !important;
#         border-color: #b8cbf0 !important;
#         background: #fafcff !important;
#     }
#     /* Emergency button */
#     .emergency-btn > button {
#         background: #fff5f5 !important;
#         border-color: #fcc !important;
#         color: #b33 !important;
#     }
#     .emergency-btn > button:hover {
#         background: #ffe8e8 !important;
#         border-color: #e66 !important;
#         box-shadow: 0 12px 32px rgba(200, 50, 50, 0.12) !important;
#     }

#     /* ----- GLASS CARDS (for other pages) ----- */
#     .glass-card {
#         background: white;
#         border-radius: 16px;
#         padding: 1.2rem 1.5rem;
#         margin: 0.8rem 0;
#         border: 1px solid #eef2f7;
#         box-shadow: 0 2px 12px rgba(0,0,0,0.02);
#         transition: 0.2s;
#     }
#     .glass-card:hover {
#         border-color: #d0dcec;
#         box-shadow: 0 4px 20px rgba(0,0,0,0.03);
#     }

#     /* ----- ADMIN METRICS ----- */
#     .metric-box {
#         background: white;
#         border-radius: 14px;
#         padding: 0.8rem 0.5rem;
#         text-align: center;
#         border: 1px solid #eef2f7;
#         box-shadow: 0 2px 8px rgba(0,0,0,0.02);
#     }
#     .metric-box .value {
#         font-size: 2rem;
#         font-weight: 700;
#     }

#     /* ----- RESPONSIVE ----- */
#     @media (max-width: 768px) {
#         .main-header { font-size: 2rem; }
#         div[data-testid="stButton"] > button { min-height: 100px; padding: 1rem 0.5rem; }
#     }

#     /* ----- CHAT INPUT ----- */
#     .stChatInput > div {
#         border-radius: 30px !important;
#         border: 1px solid #d0dcec !important;
#         box-shadow: none !important;
#     }
#     .stChatInput > div:focus-within {
#         border-color: #4a6fa5 !important;
#         box-shadow: 0 0 0 3px rgba(74,111,165,0.1) !important;
#     }

#     /* SIDEBAR SELECT */
#     section[data-testid="stSidebar"] .stSelectbox > div {
#         border-radius: 20px;
#         border: 1px solid #e8ecf4;
#         background: white;
#     }
# </style>
# """, unsafe_allow_html=True)

# # -----------------------------------------------------------------------------
# # 3. INIT SESSION STATE
# # -----------------------------------------------------------------------------
# init_session_state()

# # -----------------------------------------------------------------------------
# # 4. SIDEBAR – LANGUAGE & NAVIGATION
# # -----------------------------------------------------------------------------
# lang = st.sidebar.selectbox(
#     "🌐 Language",
#     options=list(SUPPORTED_LANGUAGES.keys()),
#     format_func=lambda x: SUPPORTED_LANGUAGES[x],
#     index=list(SUPPORTED_LANGUAGES.keys()).index(st.session_state.language),
#     key="lang_selector"
# )
# st.session_state.language = lang

# T = lambda k: get_text(lang, k)

# st.sidebar.markdown(f"<h1>🏥 GraminCare</h1>", unsafe_allow_html=True)
# st.sidebar.markdown("---")

# pages = {
#     "Home": T("nav_home"),
#     "Consult": T("nav_consult"),
#     "Hospitals": T("nav_hospitals"),
#     "Appointment": T("nav_appointment"),
#     "Medicines": T("nav_medicines"),
#     "Records": T("nav_records"),
#     "Emergency": T("nav_emergency"),
#     "Admin": T("nav_admin")
# }

# page_display = st.sidebar.radio("", list(pages.values()), index=0)
# page_map = {v: k for k, v in pages.items()}
# selected = page_map[page_display]

# st.sidebar.markdown("---")
# st.sidebar.caption("❤️ Made for rural communities")

# # -----------------------------------------------------------------------------
# # 5. PAGE ROUTING
# # -----------------------------------------------------------------------------

# if selected == "Home":
#     st.markdown(f'<div class="main-header">GraminCare</div>', unsafe_allow_html=True)
#     st.markdown(f'<div class="main-tagline">{T("tagline")}</div>', unsafe_allow_html=True)
#     st.markdown(f'<div class="disclaimer-box">⚠️ {T("disclaimer")}</div>', unsafe_allow_html=True)

#     # Grid of buttons (styled as cards)
#     col1, col2, col3 = st.columns(3)
#     with col1:
#         if st.button("💬\n" + T("nav_consult"), use_container_width=True):
#             st.session_state.page = "Consult"
#             st.rerun()
#     with col2:
#         if st.button("🏥\n" + T("nav_hospitals"), use_container_width=True):
#             st.session_state.page = "Hospitals"
#             st.rerun()
#     with col3:
#         if st.button("📅\n" + T("nav_appointment"), use_container_width=True):
#             st.session_state.page = "Appointment"
#             st.rerun()

#     col4, col5, col6 = st.columns(3)
#     with col4:
#         if st.button("💊\n" + T("nav_medicines"), use_container_width=True):
#             st.session_state.page = "Medicines"
#             st.rerun()
#     with col5:
#         if st.button("📋\n" + T("nav_records"), use_container_width=True):
#             st.session_state.page = "Records"
#             st.rerun()
#     with col6:
#         # Emergency button with special class
#         st.markdown('<div class="emergency-btn">', unsafe_allow_html=True)
#         if st.button("🚨\n" + T("nav_emergency"), use_container_width=True):
#             st.session_state.page = "Emergency"
#             st.rerun()
#         st.markdown('</div>', unsafe_allow_html=True)

#     st.markdown("---")
#     col_admin = st.columns([1, 2, 1])[1]
#     with col_admin:
#         if st.button("📊 " + T("nav_admin"), use_container_width=True):
#             st.session_state.page = "Admin"
#             st.rerun()

# elif selected == "Consult":
#     render_chat(lang)
# elif selected == "Hospitals":
#     st.header(T("hospital_title"))
#     st.caption(T("hospital_demo_label"))
#     hospitals = get_all_hospitals()
#     for h in hospitals:
#         st.markdown(
#             f"""
#             <div class="glass-card">
#                 <b>{h['name']}</b> – {h['type']}<br>
#                 📍 {h['location']} – {h['distance_km']} km<br>
#                 📞 {h['phone']}<br>
#                 🛠️ {', '.join(h['services'])}<br>
#                 {'🚨 Emergency available' if h['emergency'] else ''}
#             </div>
#             """,
#             unsafe_allow_html=True
#         )
# elif selected == "Appointment":
#     render_appointments(lang)
# elif selected == "Medicines":
#     render_medicines(lang)
# elif selected == "Records":
#     render_records(lang)
# elif selected == "Emergency":
#     render_emergency(lang)
# elif selected == "Admin":
#     render_admin(lang)

# # Handle page redirect if set by home buttons
# if hasattr(st.session_state, "page") and st.session_state.page:
#     # We use rerun already, so this is just a backup
#     pass








import streamlit as st
from database import init_session_state
from language import get_text, SUPPORTED_LANGUAGES
from chat_view import render_chat
from appointment_view import render_appointments
from medicine_view import render_medicines
from health_record_view import render_records
from emergency_view import render_emergency
from admin_view import render_admin
from hospitals import get_all_hospitals, sort_by_distance

# # -----------------------------------------------------------------------------
# # PAGE CONFIG
# # -----------------------------------------------------------------------------
# st.set_page_config(
#     page_title="GraminCare – Accessible Healthcare",
#     page_icon="🏥",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # -----------------------------------------------------------------------------
# # CUSTOM CSS – CLEAN AND RELIABLE
# # -----------------------------------------------------------------------------
# st.markdown("""
# <style>
#     .stApp { background: #f8faff; }
#     section[data-testid="stSidebar"] { background: #ffffff !important; border-right: 1px solid #e8ecf4; }
#     .main-header { font-size: 2.8rem; font-weight: 700; color: #1e3c72; }
#     .main-tagline { font-size: 1.2rem; color: #4a6fa5; border-left: 4px solid #4a6fa5; padding-left: 1rem; }
#     .disclaimer-box { background: #fff9e6; border-left: 6px solid #f5b042; padding: 0.8rem 1.5rem; border-radius: 8px; margin: 1rem 0; }
#     div[data-testid="stButton"] > button { 
#         background: white; border: 1px solid #eef2f7; border-radius: 20px; 
#         padding: 1.2rem 0.8rem; box-shadow: 0 4px 16px rgba(0,0,0,0.04);
#         transition: all 0.25s ease; color: #1e3c72; font-weight: 600;
#         width: 100%; min-height: 120px; display: flex; flex-direction: column; align-items: center; justify-content: center;
#     }
#     div[data-testid="stButton"] > button:hover { 
#         transform: translateY(-6px); box-shadow: 0 12px 32px rgba(74,111,165,0.10); border-color: #b8cbf0; 
#     }
#     .emergency-btn > button { background: #fff5f5; border-color: #fcc; color: #b33; }
#     .emergency-btn > button:hover { background: #ffe8e8; border-color: #e66; }
#     .glass-card { background: white; border-radius: 16px; padding: 1.2rem; margin: 0.8rem 0; border: 1px solid #eef2f7; }
#     .metric-box { background: white; border-radius: 14px; padding: 0.8rem; text-align: center; border: 1px solid #eef2f7; }
# </style>
# """, unsafe_allow_html=True)

# # -----------------------------------------------------------------------------
# # INIT SESSION
# # -----------------------------------------------------------------------------
# init_session_state()

# # -----------------------------------------------------------------------------
# # SIDEBAR
# # -----------------------------------------------------------------------------
# lang = st.sidebar.selectbox(
#     "🌐 Language",
#     options=list(SUPPORTED_LANGUAGES.keys()),
#     format_func=lambda x: SUPPORTED_LANGUAGES[x],
#     index=list(SUPPORTED_LANGUAGES.keys()).index(st.session_state.language)
# )
# st.session_state.language = lang
# T = lambda k: get_text(lang, k)

# st.sidebar.markdown("<h1 style='font-size:1.8rem;'>🏥 GraminCare</h1>", unsafe_allow_html=True)
# st.sidebar.markdown("---")

# pages = {
#     "Home": T("nav_home"),
#     "Consult": T("nav_consult"),
#     "Hospitals": T("nav_hospitals"),
#     "Appointment": T("nav_appointment"),
#     "Medicines": T("nav_medicines"),
#     "Records": T("nav_records"),
#     "Emergency": T("nav_emergency"),
#     "Admin": T("nav_admin")
# }
# page_display = st.sidebar.radio("", list(pages.values()), index=0)
# page_map = {v: k for k, v in pages.items()}
# selected = page_map[page_display]

# st.sidebar.markdown("---")
# st.sidebar.caption("❤️ Made for rural communities")

# # -----------------------------------------------------------------------------
# # PAGE ROUTING
# # -----------------------------------------------------------------------------
# if selected == "Home":
#     st.markdown(f'<div class="main-header">🏥 GraminCare</div>', unsafe_allow_html=True)
#     st.markdown(f'<div class="main-tagline">{T("tagline")}</div>', unsafe_allow_html=True)
#     st.markdown(f'<div class="disclaimer-box">⚠️ {T("disclaimer")}</div>', unsafe_allow_html=True)

#     col1, col2, col3 = st.columns(3)
#     with col1:
#         if st.button("💬\n" + T("nav_consult"), use_container_width=True):
#             st.session_state.page = "Consult"
#             st.rerun()
#     with col2:
#         if st.button("🏥\n" + T("nav_hospitals"), use_container_width=True):
#             st.session_state.page = "Hospitals"
#             st.rerun()
#     with col3:
#         if st.button("📅\n" + T("nav_appointment"), use_container_width=True):
#             st.session_state.page = "Appointment"
#             st.rerun()

#     col4, col5, col6 = st.columns(3)
#     with col4:
#         if st.button("💊\n" + T("nav_medicines"), use_container_width=True):
#             st.session_state.page = "Medicines"
#             st.rerun()
#     with col5:
#         if st.button("📋\n" + T("nav_records"), use_container_width=True):
#             st.session_state.page = "Records"
#             st.rerun()
#     with col6:
#         st.markdown('<div class="emergency-btn">', unsafe_allow_html=True)
#         if st.button("🚨\n" + T("nav_emergency"), use_container_width=True):
#             st.session_state.page = "Emergency"
#             st.rerun()
#         st.markdown('</div>', unsafe_allow_html=True)

#     st.markdown("---")
#     col_admin = st.columns([1, 2, 1])[1]
#     with col_admin:
#         if st.button("📊 " + T("nav_admin"), use_container_width=True):
#             st.session_state.page = "Admin"
#             st.rerun()

# elif selected == "Consult":
#     render_chat(lang)
# elif selected == "Hospitals":
#     st.header(T("hospital_title"))
#     st.caption(T("hospital_demo_label"))
#     hospitals = sort_by_distance(get_all_hospitals())
#     for h in hospitals:
#         st.markdown(
#             f"""
#             <div class="glass-card">
#                 <b>{h['name']}</b> – {h['type']}<br>
#                 📍 {h['location']} – {h['distance_km']} km<br>
#                 📞 {h['phone']}<br>
#                 🛠️ {', '.join(h['services'])}<br>
#                 {'🚨 Emergency available' if h['emergency'] else ''}
#             </div>
#             """,
#             unsafe_allow_html=True
#         )
# elif selected == "Appointment":
#     render_appointments(lang)
# elif selected == "Medicines":
#     render_medicines(lang)
# elif selected == "Records":
#     render_records(lang)
# elif selected == "Emergency":
#     render_emergency(lang)
# elif selected == "Admin":
#     render_admin(lang)

# # If navigation was triggered by home buttons, handle the rerun
# if hasattr(st.session_state, "page") and st.session_state.page:
#     # The buttons already call st.rerun, so this is just a fallback
#     pass




import streamlit as st
from database import init_session_state
from language import get_text, SUPPORTED_LANGUAGES
from chat_view import render_chat
from appointment_view import render_appointments
from medicine_view import render_medicines
from health_record_view import render_records
from emergency_view import render_emergency
from admin_view import render_admin
from hospitals import get_all_hospitals, sort_by_distance

# -----------------------------------------------------------------------------
# PAGE CONFIG
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="GraminCare – Accessible Healthcare",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------------------------------------------
# CUSTOM CSS – PROFESSIONAL LANDING PAGE STYLE (Matches the "Curely" reference)
# -----------------------------------------------------------------------------
st.markdown("""
<style>
    /* ----- RESET & BASE ----- */
    .stApp { background: #fafcff; }
    section[data-testid="stSidebar"] { background: #ffffff !important; border-right: 1px solid #e8ecf4; }

    /* ----- TOP NAV BAR (Simulated in Streamlit) ----- */
    .top-nav {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.8rem 0rem;
        border-bottom: 1px solid #eef2f7;
        margin-bottom: 1.5rem;
    }
    .nav-logo {
        font-size: 1.8rem;
        font-weight: 700;
        color: #1e3c72;
        letter-spacing: -0.5px;
    }
    .nav-logo span { color: #4a6fa5; }
    .nav-links {
        display: flex;
        gap: 1.8rem;
        font-weight: 500;
        color: #2c3e50;
    }
    .nav-links a {
        text-decoration: none;
        color: #2c3e50;
        transition: 0.2s;
        cursor: pointer;
    }
    .nav-links a:hover { color: #4a6fa5; }
    .nav-btn {
        background: #1e3c72;
        color: white !important;
        padding: 0.4rem 1.5rem;
        border-radius: 30px;
        font-weight: 600;
        border: none;
        transition: 0.3s;
        cursor: pointer;
    }
    .nav-btn:hover {
        background: #2a5298;
        box-shadow: 0 4px 14px rgba(30, 60, 114, 0.3);
        transform: translateY(-2px);
    }

    /* ----- HERO SECTION ----- */
    .hero-section {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        padding: 1rem 0 2rem 0;
        gap: 2rem;
    }
    .hero-text { flex: 1.2; }
    .hero-text h1 {
        font-size: 3.2rem;
        font-weight: 700;
        color: #1e3c72;
        line-height: 1.1;
        margin-bottom: 0.5rem;
    }
    .hero-text h1 span { color: #4a6fa5; }
    .hero-text p {
        font-size: 1.2rem;
        color: #5a6f8c;
        max-width: 500px;
        margin: 0.8rem 0 1.5rem 0;
    }
    .hero-buttons {
        display: flex;
        gap: 1rem;
        flex-wrap: wrap;
    }
    .hero-buttons .primary-btn {
        background: #1e3c72;
        color: white;
        padding: 0.8rem 2.2rem;
        border-radius: 40px;
        font-weight: 600;
        border: none;
        box-shadow: 0 4px 16px rgba(30, 60, 114, 0.2);
        transition: 0.3s;
        cursor: pointer;
        font-size: 1rem;
    }
    .hero-buttons .primary-btn:hover {
        background: #2a5298;
        transform: translateY(-3px);
        box-shadow: 0 8px 24px rgba(30, 60, 114, 0.3);
    }
    .hero-buttons .secondary-btn {
        background: transparent;
        color: #1e3c72;
        padding: 0.8rem 2.2rem;
        border-radius: 40px;
        font-weight: 600;
        border: 2px solid #d0dcec;
        transition: 0.3s;
        cursor: pointer;
        font-size: 1rem;
    }
    .hero-buttons .secondary-btn:hover {
        border-color: #4a6fa5;
        background: #f0f7ff;
        transform: translateY(-3px);
    }
    .hero-image {
        flex: 0.8;
        background: linear-gradient(135deg, #e0eaff, #f0f4ff);
        border-radius: 30px;
        padding: 2rem;
        text-align: center;
        font-size: 5rem;
        box-shadow: 0 12px 40px rgba(0,0,0,0.02);
        border: 1px solid #f0f4ff;
    }

    /* ----- TRUST / RATING BADGE ----- */
    .trust-badge {
        display: flex;
        flex-wrap: wrap;
        gap: 2.5rem;
        align-items: center;
        padding: 1.2rem 0;
        margin: 0.5rem 0 1.5rem 0;
        border-top: 1px solid #eef2f7;
        border-bottom: 1px solid #eef2f7;
    }
    .trust-item {
        display: flex;
        align-items: center;
        gap: 0.6rem;
    }
    .trust-item .stars {
        color: #f5a623;
        font-size: 1.2rem;
        letter-spacing: 2px;
    }
    .trust-item .number {
        font-weight: 700;
        font-size: 1.6rem;
        color: #1e3c72;
        line-height: 1;
    }
    .trust-item .label {
        color: #5a6f8c;
        font-size: 0.9rem;
    }

    /* ----- CORE SERVICES GRID ----- */
    .services-title {
        font-size: 2rem;
        font-weight: 700;
        color: #1e3c72;
        text-align: center;
        margin: 2.5rem 0 1rem 0;
    }
    .services-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
        gap: 1.5rem;
        margin: 1.5rem 0 2rem 0;
    }
    .service-card {
        background: white;
        border-radius: 24px;
        padding: 2rem 0.5rem;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0,0,0,0.02);
        border: 1px solid #f0f4ff;
        transition: all 0.3s ease;
        cursor: pointer;
        min-height: 160px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
    }
    .service-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 16px 48px rgba(74, 111, 165, 0.08);
        border-color: #b8cbf0;
        background: #ffffff;
    }
    .service-card .icon { font-size: 2.8rem; margin-bottom: 0.4rem; }
    .service-card .name { font-weight: 600; color: #1e3c72; font-size: 1.1rem; }
    .service-card .desc { font-size: 0.75rem; color: #7a8ca5; margin-top: 0.2rem; }

    /* ----- FOOTER ----- */
    .footer {
        text-align: center;
        padding: 2rem 0 0.5rem 0;
        border-top: 1px solid #eef2f7;
        margin-top: 2rem;
        color: #7a8ca5;
        font-size: 0.85rem;
    }

    /* ----- RESPONSIVE FINE-TUNE ----- */
    @media (max-width: 768px) {
        .hero-text h1 { font-size: 2.2rem; }
        .top-nav { flex-direction: column; gap: 0.5rem; }
        .nav-links { flex-wrap: wrap; justify-content: center; gap: 1rem; }
        .trust-badge { justify-content: center; gap: 1.5rem; }
    }

    /* Fix for Streamlit buttons inside the hero */
    .hero-buttons .stButton > button {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
        box-shadow: none !important;
        color: inherit !important;
        font-size: inherit !important;
        width: auto !important;
        min-height: auto !important;
        display: inline-block !important;
    }
    /* For the service cards, we'll use the st.button styling already in place */
    /* But we want the card hover to apply to the button too */
    .service-card .stButton > button {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
        margin: 0 !important;
        width: 100% !important;
        height: 100% !important;
        min-height: 160px !important;
        color: inherit !important;
        font-weight: inherit !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: center !important;
        border-radius: 24px !important;
        transition: none !important;
    }
    .service-card {
        position: relative;
    }
    .service-card .stButton {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        z-index: 2;
        opacity: 0;
    }
    /* But actually, we want the button to be invisible but clickable */
    /* We'll use the standard Streamlit button and just hide its text */
    /* For simplicity, we'll just use the button text as the card content */
    /* The easiest reliable way: just use st.button and style it to look like the card */
    /* We already have global button styling, so we'll let it inherit */
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# INIT SESSION
# -----------------------------------------------------------------------------
init_session_state()

# -----------------------------------------------------------------------------
# SIDEBAR
# -----------------------------------------------------------------------------
lang = st.sidebar.selectbox(
    "🌐 Language",
    options=list(SUPPORTED_LANGUAGES.keys()),
    format_func=lambda x: SUPPORTED_LANGUAGES[x],
    index=list(SUPPORTED_LANGUAGES.keys()).index(st.session_state.language)
)
st.session_state.language = lang
T = lambda k: get_text(lang, k)

st.sidebar.markdown("<h1 style='font-size:1.8rem;'>🏥 GraminCare</h1>", unsafe_allow_html=True)
st.sidebar.markdown("---")

pages = {
    "Home": T("nav_home"),
    "Consult": T("nav_consult"),
    "Hospitals": T("nav_hospitals"),
    "Appointment": T("nav_appointment"),
    "Medicines": T("nav_medicines"),
    "Records": T("nav_records"),
    "Emergency": T("nav_emergency"),
    "Admin": T("nav_admin")
}
page_display = st.sidebar.radio("", list(pages.values()), index=0)
page_map = {v: k for k, v in pages.items()}
selected = page_map[page_display]

st.sidebar.markdown("---")
st.sidebar.caption("❤️ Made for rural communities")

# -----------------------------------------------------------------------------
# PAGE ROUTING
# -----------------------------------------------------------------------------

# ---------- HOME PAGE – LANDING PAGE (Matches the "Curely" reference) ----------
if selected == "Home":

    # --- TOP NAVIGATION BAR (Simulated) ---
    col_logo, col_nav, col_btn = st.columns([1, 3, 1.2])
    with col_logo:
        st.markdown('<div class="nav-logo">🏥 Gramin<span>Care</span></div>', unsafe_allow_html=True)
    with col_nav:
        st.markdown("""
        <div class="nav-links">
            <a>Home</a>
            <a>Services</a>
            <a>About</a>
            <a>Contact</a>
        </div>
        """, unsafe_allow_html=True)
    with col_btn:
        # Book Appointment button in the nav
        if st.button("📅 Book Appointment", key="nav_book_appt"):
            st.session_state.page = "Appointment"
            st.rerun()

    st.markdown("<hr style='margin:0 0 1.5rem 0; border-color:#eef2f7;'>", unsafe_allow_html=True)

    # --- HERO SECTION ---
    col_hero_text, col_hero_image = st.columns([1.6, 1])
    with col_hero_text:
        st.markdown("""
        <div class="hero-text">
            <h1>Your Health, <span>Our Priority</span></h1>
            <p>Trusted care with advanced AI-assisted guidance to support your health and wellbeing, right from your community.</p>
        </div>
        """, unsafe_allow_html=True)
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("📅 Book Appointment", key="hero_appt", use_container_width=True):
                st.session_state.page = "Appointment"
                st.rerun()
        with col_btn2:
            if st.button("💬 Learn More", key="hero_learn", use_container_width=True):
                st.session_state.page = "Consult"
                st.rerun()

    with col_hero_image:
        st.markdown("""
        <div class="hero-image">
            🏥<br>
            <span style="font-size:1rem; color:#4a6fa5; font-weight:600;">24/7 Care</span>
        </div>
        """, unsafe_allow_html=True)

    # --- TRUST BADGE (4.9 rating etc.) ---
    st.markdown("""
    <div class="trust-badge">
        <div class="trust-item">
            <div>
                <div class="stars">⭐️⭐️⭐️⭐️⭐️</div>
                <div style="font-size:0.9rem;">4.9 (600+ reviews)</div>
            </div>
        </div>
        <div class="trust-item">
            <div>
                <div class="number">10K+</div>
                <div class="label">Consultations</div>
            </div>
        </div>
        <div class="trust-item">
            <div>
                <div class="number">98%</div>
                <div class="label">Satisfaction</div>
            </div>
        </div>
        <div class="trust-item">
            <div>
                <div class="number">🏅</div>
                <div class="label">Trusted by communities</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- CORE SERVICES SECTION ---
    st.markdown('<div class="services-title">🌟 Core Services</div>', unsafe_allow_html=True)

    col_s1, col_s2, col_s3 = st.columns(3)
    with col_s1:
        if st.button("💬 AI Consultation\n\nGet instant health guidance", use_container_width=True, key="srv_consult"):
            st.session_state.page = "Consult"
            st.rerun()
    with col_s2:
        if st.button("🏥 Find Healthcare\n\nLocate nearby facilities", use_container_width=True, key="srv_hospitals"):
            st.session_state.page = "Hospitals"
            st.rerun()
    with col_s3:
        if st.button("📅 Request Appointment\n\nBook a visit", use_container_width=True, key="srv_appt"):
            st.session_state.page = "Appointment"
            st.rerun()

    col_s4, col_s5, col_s6 = st.columns(3)
    with col_s4:
        if st.button("💊 Medicine Reminders\n\nTrack your medications", use_container_width=True, key="srv_meds"):
            st.session_state.page = "Medicines"
            st.rerun()
    with col_s5:
        if st.button("📋 Health Records\n\nView your history", use_container_width=True, key="srv_records"):
            st.session_state.page = "Records"
            st.rerun()
    with col_s6:
        st.markdown('<div class="emergency-btn" style="width:100%;">', unsafe_allow_html=True)
        if st.button("🚨 Emergency Help\n\nCall 112", use_container_width=True, key="srv_emergency"):
            st.session_state.page = "Emergency"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # Admin access (subtle)
    st.markdown("---")
    col_admin = st.columns([2, 1, 2])[1]
    with col_admin:
        if st.button("📊 Professional Dashboard (Admin)", use_container_width=True, key="srv_admin"):
            st.session_state.page = "Admin"
            st.rerun()

    # --- FOOTER ---
    st.markdown("""
    <div class="footer">
        © 2025 GraminCare Health Foundation &nbsp;|&nbsp; Accessible healthcare for every community &nbsp;|&nbsp; ⚠️ Prototype – not for clinical use
    </div>
    """, unsafe_allow_html=True)


# ---------- OTHER PAGES (Unchanged, fully functional) ----------
elif selected == "Consult":
    render_chat(lang)
elif selected == "Hospitals":
    st.header(T("hospital_title"))
    st.caption(T("hospital_demo_label"))
    hospitals = sort_by_distance(get_all_hospitals())
    for h in hospitals:
        st.markdown(
            f"""
            <div style="background:white; border-radius:16px; padding:1.2rem; margin:0.8rem 0; border:1px solid #eef2f7;">
                <b>{h['name']}</b> – {h['type']}<br>
                📍 {h['location']} – {h['distance_km']} km<br>
                📞 {h['phone']}<br>
                🛠️ {', '.join(h['services'])}<br>
                {'🚨 Emergency available' if h['emergency'] else ''}
            </div>
            """,
            unsafe_allow_html=True
        )
elif selected == "Appointment":
    render_appointments(lang)
elif selected == "Medicines":
    render_medicines(lang)
elif selected == "Records":
    render_records(lang)
elif selected == "Emergency":
    render_emergency(lang)
elif selected == "Admin":
    render_admin(lang)

# Handle session page navigation if triggered elsewhere
if hasattr(st.session_state, "page") and st.session_state.page and st.session_state.page != selected:
    st.rerun()