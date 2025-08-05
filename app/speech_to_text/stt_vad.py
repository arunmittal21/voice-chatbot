import speech_recognition as sr
import queue
import numpy as np
import logging
import time
import webrtcvad
import audioop
import streamlit as st
from pydub import AudioSegment
from threading import Thread

logger = logging.getLogger(__name__)
recognizer = sr.Recognizer()
recognizer.dynamic_energy_threshold = True
vad = webrtcvad.Vad(0)  # aggressive

def get_audio_queue():
    if "audio_queue" not in st.session_state:
        st.session_state.audio_queue = queue.Queue()
    return st.session_state.audio_queue

def downsample_and_mono(pcm_bytes, input_sample_rate=48000, input_channels=2):
    audio = AudioSegment(
        data=pcm_bytes,
        sample_width=2,
        frame_rate=input_sample_rate,
        channels=input_channels
    )
    audio = audio.set_frame_rate(16000).set_channels(1)
    return audio.raw_data

def transcribe_from_queue(min_speech_sec=1, silence_timeout=0.6, max_total_sec=6):
    buffer = bytearray()
    start_time = time.time()
    last_audio_time = time.time()
    speaking_started = False

    audio_queue = get_audio_queue()

    while time.time() - start_time < max_total_sec:
        try:
            data = audio_queue.get(timeout=0.5)
            mono_16k = downsample_and_mono(data, input_sample_rate=48000, input_channels=2)
            buffer.extend(mono_16k)
            last_audio_time = time.time()
            speaking_started = True
            start_time = time.time()

        except queue.Empty:
            if speaking_started and (time.time() - last_audio_time > silence_timeout):
                break

    if len(buffer) >= 16000 * 2 * min_speech_sec:
        try:
            audio_data = sr.AudioData(bytes(buffer), 16000, 2)
            logger.info(f"Sample rate: {audio_data.sample_rate}")
            return recognizer.recognize_google(audio_data)
        except sr.UnknownValueError:
            return "Sorry, I didn't understand."
        except sr.RequestError as e:
            return f"API error: {e}"

    return None
