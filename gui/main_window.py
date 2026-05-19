import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QSizePolicy, QSpacerItem
)
from gui.components import MicButton, CommandInput, ChatDisplay, StatusLabel
from gui.wave_widget import WaveWidget
from audio.worker import VoiceWorker

# Import assistant and optional TTS
from core.assistant import Assistant
from audio.tts import TextToSpeech


class JarvisUI(QWidget):
    def __init__(self, assistant):
        super().__init__()
        self.assistant = assistant
        self.worker = None  # will hold active VoiceWorker
        self.setWindowTitle("Jarvis AI")
        self.setGeometry(300, 100, 650, 750)
        self.setMinimumSize(500, 600)
        self.init_ui()
        self.load_styles()

    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(12)

        self.status = StatusLabel()
        self.wave = WaveWidget()
        self.wave.setMinimumHeight(220)
        self.wave.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        self.chat = ChatDisplay()
        self.chat.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.mic = MicButton()
        mic_layout = QHBoxLayout()
        mic_layout.addStretch()
        mic_layout.addWidget(self.mic)
        mic_layout.addStretch()

        self.input = CommandInput()
        self.send_btn = QPushButton("Send")
        self.send_btn.setObjectName("sendButton")
        self.send_btn.setFixedHeight(45)
        input_layout = QHBoxLayout()
        input_layout.setSpacing(10)
        input_layout.addWidget(self.input)
        input_layout.addWidget(self.send_btn)

        # Connections
        self.input.returnPressed.connect(self.handle_text)
        self.send_btn.clicked.connect(self.handle_text)
        self.mic.clicked.connect(self.handle_mic)

        main_layout.addWidget(self.status)
        main_layout.addWidget(self.wave)
        main_layout.addWidget(self.chat)
        main_layout.addLayout(mic_layout)
        main_layout.addItem(QSpacerItem(20, 10, QSizePolicy.Minimum, QSizePolicy.Fixed))
        main_layout.addLayout(input_layout)
        self.setLayout(main_layout)

    def load_styles(self):
        try:
            with open("gui/styles.qss", "r") as f:
                self.setStyleSheet(f.read())
        except Exception as e:
            print("Style load error:", e)

    def handle_text(self):
        text = self.input.text().strip()
        if not text:
            return
        self.chat.add_message("user", text)
        self.status.set_status("Processing")
        self.wave.set_state("processing")
        self.input.clear()

        result = self.assistant.process(text)
        response = result["response"]
        self.chat.add_message("jarvis", response)
        self.status.set_status("Idle")
        self.wave.set_state("idle")

    def handle_mic(self):
        self.setEnabled(False)
        self.status.set_status("Listening")
        self.wave.set_state("listening")
        self.mic.animate()

        self.worker = VoiceWorker()
        self.worker.status.connect(self.update_status)
        self.worker.finished.connect(self.on_voice_result)
        self.worker.start()

    def update_status(self, text):
        self.status.set_status(text)
        if text.lower() == "listening":
            self.wave.set_state("listening")
        elif text.lower() == "processing":
            self.wave.set_state("processing")

    def on_voice_result(self, text):
        self.setEnabled(True)
        if not text:
            self.status.set_status("Idle")
            self.wave.set_state("idle")
            return

        self.chat.add_message("user", text)
        self.status.set_status("Processing")
        self.wave.set_state("processing")

        result = self.assistant.process(text)
        response = result["response"]
        self.chat.add_message("jarvis", response)
        self.status.set_status("Idle")
        self.wave.set_state("idle")

    def closeEvent(self, event):
        if self.worker and self.worker.isRunning():
            self.worker.quit()
            self.worker.wait(3000)  # wait up to 3 sec
        event.accept()


def run_app():
    # Create TTS if you want voice output (comment out if not needed)
    try:
        tts = TextToSpeech()
    except Exception:
        tts = None

    assistant = Assistant(tts=tts)
    app = QApplication(sys.argv)
    window = JarvisUI(assistant)
    window.show()
    sys.exit(app.exec_())