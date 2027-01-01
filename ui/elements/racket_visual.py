from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QColor, QPainter, QPen
from PySide6.QtWidgets import QWidget


class RacketVisual(QWidget):

    def __init__(
        self,
        fh_color,
        bh_color,
        parent=None
    ):
        super().__init__(parent)

        self.fh_color = self.init_color(
            fh_color
        )

        self.bh_color = self.init_color(
            bh_color
        )

        self.setFixedSize(120, 90)

    def init_color(self, color_input):

        if color_input.lower() == "red":
            return "#d22f5a"

        elif color_input.lower() == "black":
            return "#1c1b1b"

        elif color_input.lower() == "green":
            return "#47d128"

        elif color_input.lower() == "blue":
            return "#10a2eb"

        elif color_input.lower() == "pink":
            return "#de1fc1"

        elif color_input.lower() == "purple":
            return "#851fde"

        else:
            return "#fc8803"


    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        # --------------------
        # Trennlinie
        # --------------------

        painter.setPen(
            QPen(
                QColor("#666666"),
                2
            )
        )

        painter.drawLine(
            self.width() // 2,
            15,
            self.width() // 2,
            self.height() - 15
        )

        # --------------------
        # Vorhand
        # --------------------

        # Griff

        painter.save()

        painter.translate(
            35,
            40
        )

        painter.rotate(45)

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        painter.setBrush(
            QBrush(
                QColor("#b3835a")
            )
        )

        painter.drawRoundedRect(
            -3,
            12,
            6,
            18,
            2,
            2
        )

        # Belag

        painter.setBrush(
            QBrush(
                QColor(self.fh_color)
            )
        )

        painter.drawEllipse(
            -12,
            -12,
            24,
            24
        )

        painter.restore()

        # --------------------
        # Rückhand
        # --------------------

        painter.save()

        # Griff

        painter.translate(
            85,
            40
        )

        painter.rotate(-45)

        painter.setPen(
            Qt.PenStyle.NoPen
        )

        painter.setBrush(
            QBrush(
                QColor("#b3835a")
            )
        )

        painter.drawRoundedRect(
            -3,
            12,
            6,
            18,
            2,
            2
        )

        # Belag

        painter.setBrush(
            QBrush(
                QColor(self.bh_color)
            )
        )

        painter.drawEllipse(
            -12,
            -12,
            24,
            24
        )

        painter.restore()