import pyttsx3
from threading import Thread, Lock

engine = pyttsx3.init()

# def speak(text):
#     engine.say(text)
#     engine.runAndWait()
def speak(text):
    print(f"🗣️ Speaking: {text}")
    engine.say(text)
    engine.runAndWait()

class TTSManager:
    def __init__(self):
        self.thread = None
        self.lock = Lock()

    def speak(self, text):
        self.interrupt()  # Interrupt any previous speech first

        def run():
            with self.lock:
                engine.say(text)
                engine.runAndWait()

        self.thread = Thread(target=run)
        self.thread.start()

    def interrupt(self):
        if self.thread and self.thread.is_alive():
            engine.stop()  # Safely interrupts current utterance

    def is_speaking(self):
        return self.thread is not None and self.thread.is_alive()


tts_manager = TTSManager()
