from app.core import setup_logging, app_settings
setup_logging(app_settings.log_level)

import logging
logger = logging.getLogger(__name__)

import streamlit as st
# from app.speech_to_text import listen
# from app.text_to_speech import speak
# from app.conversation import ask_question


st.set_page_config(page_title="Voice Chatbot", layout="centered")
st.title("🗣️ Voice Chatbot with Streamlit")

from app.ui.voice_chat_ui import launch_voice_chat

container = st.container()
launch_voice_chat(container)

if __name__ == "__main__":
    pass

# # Session state
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []

# # Display history
# for entry in st.session_state.chat_history:
#     with st.chat_message(entry["role"]):
#         st.markdown(entry["content"])


# # if st.button("Start Listening"):
# #     transcript = listen()
# #     for line in transcript:
# #         reply = ask_question(line)
# #         st.write(f"💬 Assistant: {reply}")
# #         speak(reply)

# # Voice input
# if st.button("🎙️ Speak Now"):
#     user_input = listen()
#     st.session_state.chat_history.append({"role": "user", "content": user_input})
#     with st.chat_message("user"):
#         st.markdown(user_input)

#     bot_reply = ask_question(user_input, st.session_state.chat_history)
#     st.session_state.chat_history.append({"role": "assistant", "content": bot_reply})

#     with st.chat_message("assistant"):
#         st.markdown(bot_reply)
#         speak(bot_reply)
