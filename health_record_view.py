# # health_record_view.py
# # ==========================================
# # Health Records
# # ==========================================

# import streamlit as st


# def health_record_page():

#     st.header("📋 Health Records")


#     if not st.session_state.health_records:

#         st.info(
#             "No consultation records yet."
#         )

#         return


#     for record in reversed(
#         st.session_state.health_records
#     ):

#         st.subheader(
#             f"📅 {record['date']}"
#         )


#         st.write(
#             f"**Symptoms:** "
#             f"{', '.join(record['symptoms'])}"
#         )


#         st.write(
#             f"**Risk:** {record['risk']}"
#         )


#         st.write(
#             f"**Recommendation:** "
#             f"{record['recommendation']}"
#         )


#         st.divider()


# health_record_view.py
# Purpose: Display past consultations / health records.
# Dependencies: streamlit, database, language

import streamlit as st
from database import get_consultations, init_session_state
from language import get_text

def render_records(lang: str):
    init_session_state()
    T = lambda k: get_text(lang, k)
    st.header(T("records_title"))
    consultations = get_consultations()
    if not consultations:
        st.info(T("records_empty"))
        return
    for rec in reversed(consultations):
        with st.expander(f"{rec['timestamp']} – {rec['risk_level']}"):
            st.markdown(f"**Symptoms:** {', '.join(rec['symptoms']) if rec['symptoms'] else 'None detected'}")
            st.markdown(f"**Risk Level:** {rec['risk_level']}")
            st.markdown(f"**Reason:** {rec['risk_reason']}")
            st.markdown(f"**Recommendation:** {rec['recommendation']}")
            if rec.get("escalation_required"):
                st.markdown("🚨 **Escalation triggered**")