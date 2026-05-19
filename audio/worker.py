from PyQt5.QtCore import QThread, pyqtSignal
from audio.listener import AudioListener
from audio.transcriber import WhisperTranscriber


class VoiceWorker(QThread):
    finished = pyqtSignal(str)
    status = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.listener = AudioListener()

        # ❌ DO NOT load Whisper here
        self.transcriber = None

    def run(self):
        try:
            # ✅ Load inside thread (safe)
            if self.transcriber is None:
                self.transcriber = WhisperTranscriber()

            self.status.emit("Listening")

            audio_path = self.listener.record()

            if not audio_path:
                self.finished.emit("")
                return

            self.status.emit("Processing")

            text = self.transcriber.transcribe(audio_path)

            self.finished.emit(text)

        except Exception as e:
            print(f"[Worker Error] {e}")
            self.finished.emit("")