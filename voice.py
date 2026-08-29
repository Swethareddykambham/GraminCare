# # voice.py
# # ==========================================
# # GraminCare - Voice Recognition
# # ==========================================

# import whisper


# MODEL_NAME = "base"

# model = None


# def load_model():

#     global model

#     if model is None:

#         model = whisper.load_model(MODEL_NAME)

#     return model


# def transcribe_audio(audio_file):

#     model = load_model()

#     result = model.transcribe(
#         audio_file,
#         task="transcribe"
#     )

#     text = result.get(
#         "text",
#         ""
#     ).strip()

#     language = result.get(
#         "language",
#         "unknown"
#     )

#     return text, language





# voice.py
# Purpose: Optional Whisper‑based speech‑to‑text. Lazy loading, graceful fallback.
# Dependencies: streamlit, openai-whisper (optional), torch (optional)

import streamlit as st
import tempfile
import os

_whisper_available = None

def is_whisper_available():
    global _whisper_available
    if _whisper_available is not None:
        return _whisper_available
    try:
        import whisper
        _whisper_available = True
        return True
    except ImportError:
        _whisper_available = False
        return False

def transcribe_audio(audio_bytes):
    """Transcribe audio bytes to text using Whisper. Returns (text, error)."""
    if not is_whisper_available():
        return None, "Whisper is not installed. Please install openai-whisper and torch."
    try:
        import whisper
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(audio_bytes)
            tmp_path = tmp.name
        if "whisper_model" not in st.session_state:
            st.session_state.whisper_model = whisper.load_model("base")
        model = st.session_state.whisper_model
        result = model.transcribe(tmp_path)
        os.unlink(tmp_path)
        return result["text"].strip(), None
    except Exception as e:
        return None, f"Voice transcription error: {str(e)}"