import random
from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import QRectF, QTimer
from PyQt5.QtGui import QPainter, QColor, QBrush


class WaveWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.bars = [5] * 40
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_wave)
        self.state = "idle"

    def set_state(self, state):
        self.state = state
        if state == "idle":
            self.timer.stop()
            self.bars = [5] * 40
            self.update()
        else:
            self.timer.start(50)

    def update_wave(self):
        if self.state == "listening":
            self.bars = [random.randint(10, 80) for _ in range(40)]
        elif self.state == "processing":
            self.bars = [random.randint(5, 30) for _ in range(40)]
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        width = self.width()
        height = self.height()

        bar_width = width / len(self.bars)

        for i, value in enumerate(self.bars):
            x = i * bar_width
            y = height - value

            rect = QRectF(x, y, bar_width - 2, value)

            color = QColor(0, 255, 166)
            painter.setBrush(QBrush(color))
            painter.setPen(color)

            painter.drawRoundedRect(rect, 3, 3)