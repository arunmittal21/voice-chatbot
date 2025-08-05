# import pyttsx3
# import tempfile

# engine = pyttsx3.init()
# engine.setProperty('rate', 180)
# engine.setProperty('voice', 'com.apple.speech.synthesis.voice.Alex')  # Adjust per OS

# def speak_text(text: str) -> bytes:
#     with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
#         engine.save_to_file(text, f.name)
#         engine.runAndWait()
#         return open(f.name, "rb").read()


# backend/text_to_speech.py
from gtts import gTTS
import io


def speak_text(text: str) -> bytes:
    if not text or not text.strip():
        raise ValueError("No text to speak")
    tts = gTTS(text=text, lang='en')
    audio_fp = io.BytesIO()
    tts.write_to_fp(audio_fp)
    return audio_fp.getvalue()
