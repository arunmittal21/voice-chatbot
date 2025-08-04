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
