# # appointment_view.py
# # ==========================================
# # Appointment Management
# # ==========================================

# import streamlit as st
# from datetime import date

# from database import add_appointment


# def appointment_page(hospitals):

#     st.header("📅 Appointment Management")


#     st.subheader("Request an Appointment")


#     name = st.text_input(
#         "Patient Name"
#     )


#     hospital_names = [
#         h["name"]
#         for h in hospitals
#     ]


#     hospital = st.selectbox(
#         "Healthcare Facility",
#         hospital_names
#     )


#     appointment_date = st.date_input(
#         "Preferred Date",
#         min_value=date.today()
#     )


#     appointment_time = st.time_input(
#         "Preferred Time"
#     )


#     reason = st.text_area(
#         "Reason for appointment"
#     )


#     if st.button(
#         "📅 Request Appointment"
#     ):

#         if not name.strip():

#             st.warning(
#                 "Please enter your name."
#             )

#             return


#         appointment = {

#             "name": name,

#             "hospital": hospital,

#             "date": str(
#                 appointment_date
#             ),

#             "time": str(
#                 appointment_time
#             ),

#             "reason": reason,

#             "status": "Pending"
#         }


#         add_appointment(
#             appointment
#         )


#         st.success(
#             "✅ Appointment request submitted!"
#         )


#     st.divider()

#     st.subheader(
#         "Upcoming / Requested Appointments"
#     )


#     if not st.session_state.appointments:

#         st.info(
#             "No appointments yet."
#         )

#     else:

#         for appointment in st.session_state.appointments:

#             st.write(
#                 f"📅 **{appointment['date']}** "
#                 f"at **{appointment['time']}**"
#             )

#             st.write(
#                 f"🏥 {appointment['hospital']}"
#             )

#             st.write(
#                 f"Status: 🟡 {appointment['status']}"
#             )

#             st.divider()



# appointment_view.py
# Purpose: Appointment request form and list.
# Dependencies: streamlit, hospitals, database, language

import streamlit as st
from database import add_appointment, get_appointments, init_session_state
from hospitals import get_all_hospitals
from language import get_text

def render_appointments(lang: str):
    init_session_state()
    T = lambda k: get_text(lang, k)
    st.header(T("appointment_title"))
    
    with st.form("appointment_form"):
        patient_name = st.text_input(T("appointment_name"))
        facilities = [h["name"] for h in get_all_hospitals()]
        facility = st.selectbox(T("appointment_facility"), facilities) if facilities else ""
        date = st.date_input(T("appointment_date"))
        time = st.time_input(T("appointment_time"))
        reason = st.text_area(T("appointment_reason"))
        submitted = st.form_submit_button(T("appointment_submit"))
        if submitted and patient_name and facility:
            add_appointment(patient_name, facility, str(date), str(time), reason)
            st.success("Appointment request submitted (prototype simulation).")
            st.rerun()
        elif submitted:
            st.error("Please fill in patient name and facility.")
    
    st.subheader(T("appointment_list"))
    appointments = get_appointments()
    if not appointments:
        st.info(T("admin_no_appointments"))
    else:
        for a in appointments:
            status_color = "blue"
            if a["status"] == "Confirmed":
                status_color = "green"
            elif a["status"] == "Cancelled":
                status_color = "red"
            elif a["status"] == "Completed":
                status_color = "gray"
            st.markdown(
                f"""
                <div style="border:1px solid #ddd; border-radius:8px; padding:10px; margin-bottom:10px;">
                    <b>{a['patient_name']}</b> @ {a['facility']}<br>
                    {a['date']} at {a['time']}<br>
                    <span style="color:{status_color}; font-weight:bold;">{a['status']}</span>
                </div>
                """,
                unsafe_allow_html=True
            )