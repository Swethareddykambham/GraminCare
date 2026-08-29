# # medicine_view.py
# # ==========================================
# # Medicine Reminder
# # ==========================================

# import streamlit as st
# from database import add_medicine


# def medicine_page():

#     st.header("💊 Medicine Reminders")

#     st.info(
#         "Add reminders for medicines or instructions "
#         "provided by a qualified healthcare professional."
#     )


#     medicine = st.text_input(
#         "Medicine / Treatment"
#     )


#     dosage = st.text_input(
#         "Dosage / Instructions"
#     )


#     time = st.time_input(
#         "Reminder Time"
#     )


#     if st.button(
#         "➕ Add Reminder"
#     ):

#         if not medicine.strip():

#             st.warning(
#                 "Please enter the medicine name."
#             )

#             return


#         data = {

#             "medicine": medicine,

#             "dosage": dosage,

#             "time": str(time),

#             "taken": False
#         }


#         add_medicine(data)


#         st.success(
#             "💊 Reminder added!"
#         )


#     st.divider()

#     st.subheader(
#         "Today's Reminders"
#     )


#     if not st.session_state.medicines:

#         st.info(
#             "No medicine reminders."
#         )

#     else:

#         for i, med in enumerate(
#             st.session_state.medicines
#         ):

#             st.write(
#                 f"💊 **{med['medicine']}**"
#             )

#             st.write(
#                 f"Dosage: {med['dosage']}"
#             )

#             st.write(
#                 f"⏰ {med['time']}"
#             )


#             st.checkbox(
#                 "✓ Taken",
#                 key=f"medicine_{i}"
#             )

#             st.divider()




# medicine_view.py
# Purpose: Medicine reminder management.
# Dependencies: streamlit, database, language

import streamlit as st
from database import add_medicine, get_medicines, toggle_medicine_taken, init_session_state
from language import get_text

def render_medicines(lang: str):
    init_session_state()
    T = lambda k: get_text(lang, k)
    st.header(T("medicine_title"))
    st.warning(T("medicine_disclaimer"))
    
    with st.form("medicine_form"):
        name = st.text_input(T("medicine_name"))
        instructions = st.text_area(T("medicine_instructions"))
        time = st.time_input(T("medicine_time"))
        submitted = st.form_submit_button(T("medicine_add"))
        if submitted and name:
            add_medicine(name, instructions, str(time))
            st.success("Reminder added.")
            st.rerun()
        elif submitted:
            st.error("Please enter a medicine name.")
    
    st.subheader("Current Reminders")
    medicines = get_medicines()
    if not medicines:
        st.info("No medicine reminders added.")
    else:
        for m in medicines:
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                st.markdown(f"**{m['name']}**<br><small>{m['instructions']}</small>", unsafe_allow_html=True)
            with col2:
                st.write(f"🕒 {m['time']}")
            with col3:
                status = "✅ Taken" if m["taken"] else "⏳ Not taken"
                if st.button(status, key=f"med_{m['id']}"):
                    toggle_medicine_taken(m["id"])
                    st.rerun()