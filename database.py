# # database.py
# # ==========================================
# # GraminCare Prototype Database
# # ==========================================

# import streamlit as st


# def initialize_database():

#     if "appointments" not in st.session_state:

#         st.session_state.appointments = []


#     if "medicines" not in st.session_state:

#         st.session_state.medicines = []


#     if "health_records" not in st.session_state:

#         st.session_state.health_records = []


#     if "emergency_contacts" not in st.session_state:

#         st.session_state.emergency_contacts = [
#             {
#                 "name": "Emergency Services",
#                 "phone": "112"
#             }
#         ]


# def add_appointment(data):

#     st.session_state.appointments.append(data)


# def add_medicine(data):

#     st.session_state.medicines.append(data)


# def add_health_record(data):

#     st.session_state.health_records.append(data)

# database.py
# Purpose: Session‑state backed storage (CRUD). Easily replaceable with SQLite.
# Dependencies: streamlit
# Design: All functions operate on st.session_state.

import streamlit as st
import datetime
import uuid

def init_session_state():
    """Initialize all session state keys."""
    if "language" not in st.session_state:
        st.session_state.language = "en"
    if "consultations" not in st.session_state:
        st.session_state.consultations = []       # list of dicts
    if "appointments" not in st.session_state:
        st.session_state.appointments = []        # list of dicts
    if "medicines" not in st.session_state:
        st.session_state.medicines = []           # list of dicts
    if "escalations" not in st.session_state:
        st.session_state.escalations = []         # list of dicts
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []        # list of {"role": "user"|"assistant", "content": str}

def add_consultation(symptoms, risk_level, risk_reason, recommendation, escalation_required, original_text):
    """Store a consultation record."""
    record = {
        "id": str(uuid.uuid4())[:8],
        "timestamp": datetime.datetime.now().isoformat(),
        "original_text": original_text,
        "symptoms": symptoms,
        "risk_level": risk_level,
        "risk_reason": risk_reason,
        "recommendation": recommendation,
        "escalation_required": escalation_required
    }
    st.session_state.consultations.append(record)
    if escalation_required:
        add_escalation(record)
    return record

def get_consultations():
    return st.session_state.consultations

def add_appointment(patient_name, facility, date, time, reason):
    """Create a new appointment request."""
    appt = {
        "id": str(uuid.uuid4())[:8],
        "patient_name": patient_name,
        "facility": facility,
        "date": date,
        "time": time,
        "reason": reason,
        "status": "Pending"  # Pending, Confirmed, Completed, Cancelled
    }
    st.session_state.appointments.append(appt)
    return appt

def get_appointments():
    return st.session_state.appointments

def update_appointment_status(appt_id, new_status):
    for a in st.session_state.appointments:
        if a["id"] == appt_id:
            a["status"] = new_status
            return True
    return False

def add_medicine(name, instructions, time):
    """Add a medicine reminder."""
    med = {
        "id": str(uuid.uuid4())[:8],
        "name": name,
        "instructions": instructions,
        "time": time,
        "taken": False
    }
    st.session_state.medicines.append(med)
    return med

def get_medicines():
    return st.session_state.medicines

def toggle_medicine_taken(med_id):
    for m in st.session_state.medicines:
        if m["id"] == med_id:
            m["taken"] = not m["taken"]
            return True
    return False

def add_escalation(consultation_record):
    """Add an escalation record (triggered by HIGH risk)."""
    esc = {
        "id": str(uuid.uuid4())[:8],
        "consultation_id": consultation_record["id"],
        "timestamp": consultation_record["timestamp"],
        "symptoms": consultation_record["symptoms"],
        "risk_level": consultation_record["risk_level"],
        "reason": consultation_record["risk_reason"],
        "status": "Open"  # Open, Under review, Resolved
    }
    st.session_state.escalations.append(esc)

def get_escalations():
    return st.session_state.escalations

def update_escalation_status(esc_id, new_status):
    for e in st.session_state.escalations:
        if e["id"] == esc_id:
            e["status"] = new_status
            return True
    return False

def get_stats():
    """Compute dashboard statistics."""
    cons = get_consultations()
    total = len(cons)
    low = sum(1 for c in cons if c["risk_level"] == "LOW")
    moderate = sum(1 for c in cons if c["risk_level"] == "MODERATE")
    high = sum(1 for c in cons if c["risk_level"] == "HIGH")
    escalated = len(get_escalations())
    appointments = len(get_appointments())
    return {
        "total": total,
        "low": low,
        "moderate": moderate,
        "high": high,
        "escalated": escalated,
        "appointments": appointments
    }