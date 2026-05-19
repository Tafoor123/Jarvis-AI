from PyQt5.QtWidgets import QPushButton, QTextEdit, QLineEdit, QLabel
from PyQt5.QtCore import Qt, QPropertyAnimation, QSize
from PyQt5.QtGui import QFont


class MicButton(QPushButton):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(100, 100)
        self.setObjectName("micButton")
        self.setCursor(Qt.PointingHandCursor)

        self.anim = QPropertyAnimation(self, b"size")
        self.anim.setDuration(200)

    def animate(self):
        self.anim.setStartValue(QSize(100, 100))
        self.anim.setEndValue(QSize(110, 110))
        self.anim.start()


class CommandInput(QLineEdit):
    def __init__(self):
        super().__init__()
        self.setPlaceholderText("Type your command...")
        self.setObjectName("commandInput")
        self.setFixedHeight(45)
        self.setFont(QFont("Segoe UI", 11))


class ChatDisplay(QTextEdit):
    def __init__(self):
        super().__init__()
        self.setReadOnly(True)
        self.setObjectName("chatDisplay")
        self.setFont(QFont("Segoe UI", 10))

    def add_message(self, sender, text):
        if sender == "user":
            self.append(f"<p style='color:#58a6ff'><b>You:</b> {text}</p>")
        else:
            self.append(f"<p style='color:#00ffa6'><b>Jarvis:</b> {text}</p>")


class StatusLabel(QLabel):
    def __init__(self):
        super().__init__("● Idle")
        self.setAlignment(Qt.AlignCenter)
        self.setObjectName("statusLabel")

    def set_status(self, text):
        self.setText(f"● {text}")