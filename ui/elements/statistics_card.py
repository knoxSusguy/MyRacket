from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout


class PlaytimeRow(QFrame):

    def __init__(self, destination, app_signals, parent=None):
        super().__init__(parent)
        self.destination = destination
        self.app_signals = app_signals
        self.setObjectName("materialInfoRow")
        self.setCursor(Qt.CursorShape.PointingHandCursor)

class StatsCard(QFrame):

    def __init__(
        self,
        parent_page,
        data_manager,
        settings_manager,
        app_signals,
        translations,
        type,
        parent=None
    ):
        super().__init__(parent)

        self.parent_page = parent_page
        self.data_manager = data_manager
        self.settings_manager = settings_manager
        self.app_signals = app_signals
        self.tr = translations

        self.types = ["avg_playtime", "most_used"]

        if type not in self.types:
            self.type = "fallback"
            raise ValueError
        
        else:
            if type == "avg_playtime":
                self.type = type
                self.setFixedSize(240, 240)
                self.init_ui_avg_playtime()
            elif type == "most_used":
                self.type = type
                self.setFixedSize(240, 480)

        self.setObjectName("statisticsCard")

        #self.doubleClick_action = lambda: self.parent_page.set_inactive_racket(self.type)


    """def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.doubleClick_action()
            event.accept()
            return

        super().mouseDoubleClickEvent(event)"""


    def init_ui_avg_playtime(self):

        layout = QVBoxLayout()
        title = QLabel(self.tr("statisticsCard.avgPlaytime.title"))
        title.setObjectName("cardTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignLeft)

        counts = (
            (
                self.tr("statisticsCard.avgPlaytime.bladeRow"),
                f"{self.data_manager.get_avg_playtime("blade")} {self.tr("dashboard.ActiveRacketPlaytimeInfo.hour")}",
                "avg_blade_playtime",
            ),
            (
                self.tr("statisticsCard.avgPlaytime.rubberRow"),
                f"{self.data_manager.get_avg_playtime("rubber")} {self.tr("dashboard.ActiveRacketPlaytimeInfo.hour")}",
                "avg_rubber_playtime",
            ),
        )

        layout.addWidget(title)
        layout.addSpacing(12)

        for name, count, destination in counts:
            row = PlaytimeRow(destination, self.app_signals)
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


