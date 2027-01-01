from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)


class TwoDigitSpinBox(QSpinBox):

    def textFromValue(self, value: int) -> str:
        return f"{value:02d}"


class FiveMinuteSpinBox(TwoDigitSpinBox):

    def stepBy(self, steps: int) -> None:
        self.setValue(
            (self.value() + steps * 5) % 60
        )


class AddPlaytimeDialog(QDialog):

    def __init__(
        self,
        translations,
        parent=None
    ):
        super().__init__(parent)

        self.tr = translations

        self.setWindowTitle(
            self.tr("addPlaytime.windowTitle")
        )

        self.setFixedSize(
            300,
            270
        )

        self.init_ui()


    def init_ui(self):

        layout = QVBoxLayout()

        # Title
        title = QLabel(self.tr("addPlaytime.header.title"))
        title.setObjectName("title")

        # Separator
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        self.time_input = QWidget()
        self.time_input.setObjectName("timeInput")

        time_layout = QHBoxLayout(self.time_input)
        time_layout.setContentsMargins(0, 0, 0, 0)
        time_layout.setSpacing(12)
        time_layout.addStretch()

        self.hour_input = TwoDigitSpinBox()
        self.hour_input.setObjectName("playtimeHours")
        self.hour_input.setRange(0, 99)
        self.hour_input.setValue(0)

        self.minute_input = FiveMinuteSpinBox()
        self.minute_input.setObjectName("playtimeMinutes")
        self.minute_input.setRange(0, 59)
        self.minute_input.setSingleStep(5)
        self.minute_input.setValue(0)

        for spin_box in (self.hour_input, self.minute_input):
            spin_box.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )
            spin_box.setFixedSize(82, 58)
            spin_box.lineEdit().setReadOnly(True)

        colon = QLabel(":")
        colon.setObjectName("timeInputColon")

        time_layout.addWidget(self.hour_input)
        time_layout.addWidget(colon)
        time_layout.addWidget(self.minute_input)
        time_layout.addStretch()

        # Separator
        slim_line = QFrame()
        slim_line.setFrameShape(QFrame.Shape.HLine)
        slim_line.setFixedHeight(1)

        preset_layout = QHBoxLayout()
        preset_layout.setSpacing(6)

        def preset_handler(duration):
            return lambda: self.set_duration(duration)

        for key, duration in (
            ("addPlaytime.preset.oneHour", 60),
            ("addPlaytime.preset.oneAndHalfHours", 90),
            ("addPlaytime.preset.twoHours", 120),
        ):
            preset_button = QPushButton(self.tr(key))
            preset_button.setObjectName("playtimePresetButton")
            preset_button.clicked.connect(
                preset_handler(duration)
            )
            preset_layout.addWidget(preset_button)

        add_button = QPushButton(
            self.tr("addPlaytime.button.add")
        )

        cancel_button = QPushButton(
            self.tr("addPlaytime.button.cancel")
        )

        add_button.clicked.connect(
            self.accept
        )

        cancel_button.clicked.connect(
            self.reject
        )

        # Button Layout
        button_layout = QHBoxLayout()

        button_layout.addWidget(
            add_button
        )

        button_layout.addWidget(
            cancel_button
        )

        # main Layout
        layout.addWidget(title)

        layout.addWidget(line)

        layout.addSpacing(10)

        layout.addWidget(
            self.time_input
        )

        layout.addSpacing(5)
        layout.addWidget(slim_line)
        layout.addSpacing(5)

        layout.addLayout(preset_layout)

        layout.addStretch()

        layout.addLayout(
            button_layout
        )

        self.setLayout(
            layout
        )


    def get_minutes(self):
        return (
            self.hour_input.value() * 60
            + self.minute_input.value()
        )

    def set_duration(self, minutes):
        self.hour_input.setValue(minutes // 60)
        self.minute_input.setValue(minutes % 60)