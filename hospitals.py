# # hospitals.py
# # ==========================================
# # Healthcare Facility Locator
# # ==========================================

# import json


# def load_hospitals():

#     with open(
#         "hospitals.json",
#         "r",
#         encoding="utf-8"
#     ) as file:

#         return json.load(file)


# def get_hospitals():

#     return load_hospitals()


# hospitals.py
# Purpose: Load and query healthcare facility data from hospitals.json.
# Dependencies: json, streamlit (for caching)

import json
import streamlit as st

@st.cache_data
def load_hospitals():
    try:
        with open("hospitals.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("facilities", [])
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []

def get_all_hospitals():
    return load_hospitals()

def sort_by_distance(hospitals):
    return sorted(hospitals, key=lambda h: h.get("distance_km", 999.0))

def search_hospitals(query):
    if not query:
        return get_all_hospitals()
    query = query.lower()
    all_h = get_all_hospitals()
    result = []
    for h in all_h:
        if (query in h.get("name", "").lower() or
            query in h.get("location", "").lower() or
            any(query in s.lower() for s in h.get("services", []))):
            result.append(h)
    return result