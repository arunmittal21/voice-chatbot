from app.core import setup_logging, app_settings
setup_logging(app_settings.log_level)

import logging

logger = logging.getLogger(__name__)

import streamlit as st
from app.speech_to_text import listen
from app.text_to_speech import speak
from app.conversation import ask_question
from dotenv import load_dotenv
import os

load_dotenv()


st.set_page_config(page_title="Voice Chatbot", layout="centered")
st.title("🗣️ Voice Chatbot with Streamlit")

# Session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display history
for entry in st.session_state.chat_history:
    with st.chat_message(entry["role"]):
        st.markdown(entry["content"])

# Voice input
if st.button("🎙️ Speak Now"):
    user_input = listen()
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    bot_reply = ask_question(user_input, st.session_state.chat_history)
    st.session_state.chat_history.append({"role": "assistant", "content": bot_reply})

    with st.chat_message("assistant"):
        st.markdown(bot_reply)
        speak(bot_reply)
