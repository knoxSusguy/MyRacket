from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout


class ActiveRacketPlaytimeRow(QFrame):

    def __init__(self, destination, app_signals, parent=None):
        super().__init__(parent)
        self.destination = destination
        self.app_signals = app_signals
        self.setObjectName("materialInfoRow")
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    """def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            if self.destination == "rackets":
                self.app_signals.switch_to_rackets_page.emit()
            else:
                self.app_signals.switch_to_material_tab.emit(
                    self.destination
                )

        super().mouseDoubleClickEvent(event)"""

class ActiveRacketPlaytimeInfo(QFrame):

    def __init__(
        self,
        racket,
        data_manager,
        settings_manager,
        translations,
        app_signals,
        parent=None
    ):
        super().__init__(parent)

        self.data_manager = data_manager
        self.settings_manager = settings_manager
        self.tr = translations
        self.app_signals = app_signals

        self.racket = racket

        # racket parts
        self.blade = self.data_manager.get_blade_by_id(
            racket.blade_id
        )
        self.blade_playtime = self.data_manager.get_playtime_hours(self.blade)

        self.fh = self.data_manager.get_rubber_by_id(
            racket.forehand_rubber_id
        )
        self.fh_playtime = self.data_manager.get_playtime_hours(self.fh)

        self.bh = self.data_manager.get_rubber_by_id(
            racket.backhand_rubber_id
        )
        self.bh_playtime = self.data_manager.get_playtime_hours(self.bh)

        self.setObjectName(
            "infoCard"
        )

        self.setFixedSize(240, 240)
        self.init_ui()


    def init_ui(self):
        layout = QVBoxLayout()
        title = QLabel(self.tr("dashboard.ActiveRacketPlaytimeInfo.cardTitle"))
        title.setObjectName("cardTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        counts = (
            (
                self.tr("dashboard.ActiveRacketPlaytimeInfo.blade"),
                f"{self.blade_playtime} {self.tr("dashboard.ActiveRacketPlaytimeInfo.hour")}",
                "blade_playtime",
            ),
            (
                self.tr("dashboard.ActiveRacketPlaytimeInfo.fh_rubber"),
                f"{self.fh_playtime} {self.tr("dashboard.ActiveRacketPlaytimeInfo.hour")}",
                "fh_rubber_playtime",
            ),
            (
                self.tr("dashboard.ActiveRacketPlaytimeInfo.bh_rubber"),
                f"{self.bh_playtime} {self.tr("dashboard.ActiveRacketPlaytimeInfo.hour")}",
                "bh_rubber_playtime",
            ),
        )

        layout.addWidget(title)
        layout.addSpacing(12)

        for name, count, destination in counts:
            row = ActiveRacketPlaytimeRow(destination, self.app_signals)
            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(12, 7, 12, 7)

            name_label = QLabel(name)
            name_label.setObjectName("materialInfoName")
            name_label.setAttribute(
                Qt.WidgetAttribute.WA_TransparentForMouseEvents
            )

            count_label = QLabel(str(count))
            count_label.setObjectName("materialInfoCount")
            count_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            count_label.setAttribute(
                Qt.WidgetAttribute.WA_TransparentForMouseEvents
            )

            row_layout.addWidget(name_label)
            row_layout.addStretch()
            row_layout.addWidget(count_label)
            layout.addWidget(row)

        layout.addSpacing(6)
        layout.addStretch()
        layout.setContentsMargins(
            15, 15, 15, 15
        )
        self.setLayout(layout)