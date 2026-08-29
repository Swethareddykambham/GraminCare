# # admin_view.py
# # ==========================================
# # Healthcare Professional Dashboard
# # ==========================================

# import streamlit as st


# def admin_page():

#     st.header(
#         "👨‍⚕️ Healthcare Professional Dashboard"
#     )


#     st.write(
#         "This dashboard demonstrates escalation "
#         "of potentially high-risk cases."
#     )


#     records = st.session_state.health_records


#     if not records:

#         st.info(
#             "No patient cases available."
#         )

#         return


#     for index, record in enumerate(records):

#         if record["risk"] == "HIGH":

#             st.error(
#                 f"🔴 HIGH PRIORITY CASE #{index + 1}"
#             )

#             st.write(
#                 f"Date: {record['date']}"
#             )

#             st.write(
#                 f"Symptoms: "
#                 f"{', '.join(record['symptoms'])}"
#             )

#             st.write(
#                 "Recommended Action: "
#                 "Professional evaluation"
#             )


#         elif record["risk"] == "MODERATE":

#             st.warning(
#                 f"🟡 MODERATE CASE #{index + 1}"
#             )

#             st.write(
#                 f"Symptoms: "
#                 f"{', '.join(record['symptoms'])}"
#             )


#         else:

#             st.success(
#                 f"🟢 LOW PRIORITY CASE #{index + 1}"
#             )



# admin_view.py
# Purpose: Professional dashboard with statistics, escalated cases, and appointments.
# Dependencies: streamlit, database, language

import streamlit as st
from database import get_stats, get_escalations, get_appointments, update_escalation_status, init_session_state
from language import get_text

def render_admin(lang: str):
    init_session_state()
    T = lambda k: get_text(lang, k)
    st.header(T("admin_title"))
    st.caption("Prototype simulation – not a live clinical system.")
    
    stats = get_stats()
    cols = st.columns(6)
    metrics = [
        (T("admin_total"), stats["total"], "gray"),
        (T("admin_low"), stats["low"], "green"),
        (T("admin_moderate"), stats["moderate"], "orange"),
        (T("admin_high"), stats["high"], "red"),
        (T("admin_escalated"), stats["escalated"], "red"),
        (T("admin_appointments"), stats["appointments"], "blue")
    ]
    for i, (label, value, color) in enumerate(metrics):
        with cols[i]:
            st.markdown(
                f"""
                <div style="text-align:center; background:#f9f9f9; border-radius:10px; padding:10px;">
                    <div style="font-size:2rem; font-weight:bold; color:{color};">{value}</div>
                    <div style="font-size:0.9rem;">{label}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
    
    st.subheader(T("admin_escalation_title"))
    escalations = get_escalations()
    if not escalations:
        st.info(T("admin_no_escalations"))
    else:
        for e in escalations:
            with st.container():
                col1, col2, col3 = st.columns([3, 2, 2])
                with col1:
                    st.markdown(f"**Case {e['id']}** – {e['timestamp']}")
                    st.markdown(f"Symptoms: {', '.join(e['symptoms'])}")
                with col2:
                    st.markdown(f"Risk: **{e['risk_level']}**")
                    st.markdown(f"Status: **{e['status']}**")
                with col3:
                    if e["status"] == "Open":
                        if st.button(T("admin_mark_reviewing"), key=f"review_{e['id']}"):
                            update_escalation_status(e["id"], "Under review")
                            st.rerun()
                    elif e["status"] == "Under review":
                        if st.button(T("admin_mark_resolved"), key=f"resolve_{e['id']}"):
                            update_escalation_status(e["id"], "Resolved")
                            st.rerun()
                st.divider()
    
    st.subheader(T("admin_appointments"))
    appts = get_appointments()
    if not appts:
        st.info(T("admin_no_appointments"))
    else:
        for a in appts:
            st.markdown(f"**{a['patient_name']}** – {a['facility']} – {a['date']} – *{a['status']}*")