# import speech_recognition as sr

# recognizer = sr.Recognizer()

# def transcribe_audio(audio_bytes: bytes, sample_rate=16000) -> str:
#     audio_data = sr.AudioData(audio_bytes, sample_rate, 2)
#     try:
#         return recognizer.recognize_google(audio_data)
#     except sr.UnknownValueError:
#         return "Sorry, I didn't catch that."
#     except sr.RequestError as e:
#         return f"API error: {e}"


# backend/speech_to_text.py
from faster_whisper import WhisperModel
import tempfile
import os

# Load model once (outside the function for performance)
# model = WhisperModel("base", compute_type="int8")  # or "tiny", "small", etc.
model = WhisperModel("tiny", compute_type="int8", device="cpu")

def transcribe_audio(audio_bytes: bytes) -> str:
    with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as f:
        f.write(audio_bytes)
        f.flush()
        try:
            segments, _info = model.transcribe(f.name)
            text = "".join(segment.text for segment in segments)
            return text.strip()
        finally:
            os.remove(f.name)
