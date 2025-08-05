import speech_recognition as sr
import streamlit as st

recognizer = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        st.info("Listening... (Speak clearly)")
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "Sorry, I couldn't understand."
    except sr.RequestError:
        return "Speech Recognition API error."


# def listen(stop_phrase="stop listening"):
#     transcript = []
#     st.info("Voice assistant is active. Say something... (say 'stop listening' to exit)")

#     with sr.Microphone() as source:
#         while True:
#             try:
#                 st.write("🎙️ Listening...")
#                 audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
#                 text = recognizer.recognize_google(audio)
#                 st.write(f"✅ Recognized: {text}")
#                 transcript.append(text)

#                 if stop_phrase.lower() in text.lower():
#                     st.warning("🛑 Stop command received.")
#                     break

#             except sr.WaitTimeoutError:
#                 st.warning("⏳ Listening timed out. No speech detected.")
#             except sr.UnknownValueError:
#                 st.error("😕 Couldn't understand audio.")
#             except sr.RequestError as e:
#                 st.error(f"🔌 Could not request results; {e}")
#                 break

#     return transcript