# # emergency_view.py
# # ==========================================
# # Emergency Assistance
# # ==========================================

# import streamlit as st


# def emergency_page():

#     st.header("🚨 Emergency Assistance")


#     st.error(
#         "If you are experiencing a serious emergency, "
#         "seek immediate professional medical help."
#     )


#     st.subheader(
#         "Possible emergency warning signs"
#     )


#     st.write(
#         "• Difficulty breathing"
#     )

#     st.write(
#         "• Chest pain"
#     )

#     st.write(
#         "• Severe bleeding"
#     )

#     st.write(
#         "• Loss of consciousness"
#     )


#     st.divider()


#     st.subheader(
#         "📞 Emergency Services"
#     )


#     st.markdown(
#         "### **112**"
#     )


#     st.write(
#         "Use your phone's emergency calling "
#         "function to contact emergency services."
#     )


#     st.divider()


#     st.subheader(
#         "🏥 Healthcare Facilities"
#     )


#     st.write(
#         "Use the Healthcare section to locate "
#         "a nearby facility."
#     )


# emergency_view.py
# Purpose: Emergency guidance and quick access to 112 + nearby hospitals.
# Dependencies: streamlit, hospitals, language

import streamlit as st
from hospitals import get_all_hospitals, sort_by_distance
from language import get_text

def render_emergency(lang: str):
    T = lambda k: get_text(lang, k)
    st.header(T("emergency_title"))
    st.markdown(
        f"""
        <div style="text-align:center; background-color:#ffcccc; padding:20px; border-radius:15px; margin:20px 0;">
            <h1 style="font-size:4rem; color:#cc0000;">{T('emergency_number')}</h1>
            <p style="font-size:1.5rem;">📞 {T('emergency_call')}</p>
            <p>{T('emergency_instruction')}</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.subheader("🏥 Nearby Healthcare (Demo)")
    hospitals = sort_by_distance(get_all_hospitals())
    for h in hospitals[:3]:
        st.markdown(
            f"""
            <div style="border-left: 5px solid {'red' if h['emergency'] else 'gray'}; padding-left:10px; margin:10px 0;">
                <b>{h['name']}</b> – {h['type']}<br>
                📍 {h['location']} – {h['distance_km']} km<br>
                📞 {h['phone']}<br>
                {'🚨 Emergency available' if h['emergency'] else ''}
            </div>
            """,
            unsafe_allow_html=True
        )