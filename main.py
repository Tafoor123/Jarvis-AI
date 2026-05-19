import sys
from PyQt5.QtWidgets import QApplication
from gui.main_window import JarvisUI
from core.assistant import Assistant
from audio.tts import TextToSpeech   # ✅ import TTS

def main():
    app = QApplication(sys.argv)

    # 🎤 Enable voice output
    tts = TextToSpeech()
    assistant = Assistant(tts=tts)   # pass TTS into the brain

    window = JarvisUI(assistant=assistant)
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()