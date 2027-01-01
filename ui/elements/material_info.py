from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout


class MaterialInfoRow(QFrame):

    def __init__(self, destination, app_signals, parent=None):
        super().__init__(parent)
        self.destination = destination
        self.app_signals = app_signals
        self.setObjectName("materialInfoRow")
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            if self.destination == "rackets":
                self.app_signals.switch_to_rackets_page.emit()
            else:
                self.app_signals.switch_to_material_tab.emit(
                    self.destination
                )

        super().mouseDoubleClickEvent(event)


class MaterialInfo(QFrame):

    def __init__(
        self,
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

        self.setObjectName(
            "infoCard"
        )

        self.setFixedSize(240, 240)
        self.init_ui()


    def init_ui(self):
        layout = QVBoxLayout()
        title = QLabel(self.tr("dashboard.materialInfo.cardTitle"))
        title.setObjectName("cardTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        counts = (
            (
                self.tr("dashboard.materialInfo.rubbers"),
                self.data_manager.get_rubber_count(),
                "rubbers",
            ),
            (
                self.tr("dashboard.materialInfo.blades"),
                self.data_manager.get_blades_count(),
                "blades",
            ),
            (
                self.tr("dashboard.materialInfo.rackets"),
                self.data_manager.get_rackets_count(),
                "rackets",
            ),
        )

        layout.addWidget(title)
        layout.addSpacing(12)

        for name, count, destination in counts:
            row = MaterialInfoRow(destination, self.app_signals)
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