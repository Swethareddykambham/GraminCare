# # chat_view.py
# # ==========================================
# # Multilingual AI Chat
# # ==========================================

# import streamlit as st

# from ai import analyze_symptoms
# from language import get_response


# def chat_page(language):

#     st.header("💬 AI Healthcare Assistant")

#     st.write(
#         "Describe your symptoms in your preferred language."
#     )


#     if "chat_messages" not in st.session_state:

#         st.session_state.chat_messages = []


#     for message in st.session_state.chat_messages:

#         with st.chat_message(
#             message["role"]
#         ):

#             st.write(
#                 message["content"]
#             )


#     prompt = st.chat_input(
#         "Describe your symptoms..."
#     )


#     if prompt:

#         st.session_state.chat_messages.append({
#             "role": "user",
#             "content": prompt
#         })


#         result = analyze_symptoms(prompt)


#         response = get_response(
#             language,
#             result["risk"]
#         )


#         if result["escalation"]:

#             response += (
#                 "\n\n🚨 Please seek urgent professional "
#                 "medical care."
#             )


#         st.session_state.chat_messages.append({
#             "role": "assistant",
#             "content": response
#         })


#         st.rerun()


# chat_view.py
# Purpose: The consultation chat interface with AI analysis and record saving.
# Dependencies: streamlit, ai, database, language

import streamlit as st
from ai import analyze_symptoms
from database import add_consultation, init_session_state
from language import get_text

def render_chat(lang: str):
    init_session_state()
    T = lambda k: get_text(lang, k)
    st.header(T("consult_title"))
    
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            st.chat_message("user").write(msg["content"])
        else:
            st.chat_message("assistant").write(msg["content"])
    
    user_input = st.chat_input(T("consult_placeholder"))
    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        result = analyze_symptoms(user_input, lang=lang)
        symptoms_str = ", ".join(result["symptoms"]) if result["symptoms"] else T("no_symptoms")
        risk_label = T("risk_low")
        if result["risk_level"] == "MODERATE":
            risk_label = T("risk_moderate")
        elif result["risk_level"] == "HIGH":
            risk_label = T("risk_high")
        response = f"**{T('detected_symptoms')}** {symptoms_str}\n\n"
        response += f"**{T('risk_explanation')}** {risk_label} – {result['risk_reason']}\n\n"
        response += f"**{T('recommendation')}** {result['recommendation']}\n\n"
        if result["escalation_required"]:
            response += f"🚨 {T('escalation_required')}"
        add_consultation(
            symptoms=result["symptoms"],
            risk_level=result["risk_level"],
            risk_reason=result["risk_reason"],
            recommendation=result["recommendation"],
            escalation_required=result["escalation_required"],
            original_text=user_input
        )
        st.session_state.chat_history.append({"role": "assistant", "content": response})
        st.rerun()