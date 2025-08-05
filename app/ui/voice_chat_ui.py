import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode, AudioProcessorBase
from app.speech_to_text import transcribe_from_queue, get_audio_queue
from app.conversation import ask_question
from app.text_to_speech import tts_manager
import queue
import logging
import time

logger = logging.getLogger(__name__)

def clear_audio_queue():
    audio_queue = get_audio_queue()
    while not audio_queue.empty():
        try:
            audio_queue.get_nowait()
        except queue.Empty:
            break

class AudioProcessor(AudioProcessorBase):
    def recv(self, frame):
        pcm = frame.to_ndarray().flatten().astype("int16").tobytes()
        audio_queue = get_audio_queue()
        audio_queue.put(pcm)
        return frame

def launch_voice_chat(container):
    st.title("🎤 Voice Chatbot")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "last_transcript" not in st.session_state:
        st.session_state.last_transcript = ""
    if "should_stop" not in st.session_state:
        st.session_state.should_stop = False
    if "is_listening" not in st.session_state:
        st.session_state.is_listening = False
    if "webrtc_connected" not in st.session_state:
        st.session_state.webrtc_connected = False

    mic_status = st.empty()
    output_area = st.empty()

    webrtc_ctx = webrtc_streamer(
        key="voice-bot",
        mode=WebRtcMode.SENDONLY,
        audio_processor_factory=AudioProcessor,
        media_stream_constraints={"audio": True, "video": False},
        async_processing=True,
    )

    # Button controls
    start_clicked = st.button("🎙️ Start Listening", key="start_button")
    stop_clicked = st.button("🛑 Stop Listening", key="stop_button")

    if start_clicked:
        st.session_state.is_listening = True
        st.session_state.should_stop = False
        clear_audio_queue()
    elif stop_clicked:
        st.session_state.should_stop = True
        st.session_state.is_listening = False
        mic_status.warning("🛑 Voice assistant stopped.")

    if webrtc_ctx.state.playing and not st.session_state.webrtc_connected:
        st.session_state.webrtc_connected = True
        st.session_state.is_listening = True

    if webrtc_ctx.state.playing and st.session_state.is_listening and not st.session_state.should_stop:
        mic_status.markdown("🎙️ Listening...")

        text = transcribe_from_queue()
        if text and text != st.session_state.last_transcript:
            st.session_state.last_transcript = text

            if text.lower().startswith("sorry") or text.lower().startswith("api error"):
                output_area.warning(f"⚠️ {text}")
            else:
                if tts_manager.is_speaking():
                    tts_manager.interrupt()
                    clear_audio_queue()

                st.session_state.chat_history.append({"role": "user", "content": text})
                logger.info(f"User said: {text}")

                reply = ask_question(text, history=st.session_state.chat_history)
                st.session_state.chat_history.append({"role": "assistant", "content": reply})
                logger.info(f"Assistant replied: {reply}")

                tts_manager.speak(reply)

        time.sleep(0.1)

    elif not webrtc_ctx.state.playing:
        st.session_state.is_listening = False
        mic_status.warning("🔌 WebRTC not connected")
