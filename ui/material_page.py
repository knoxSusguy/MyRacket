from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from ui.tabs.blade_tab import BladeTab
from ui.tabs.rubber_tab import RubberTab


class MaterialPage(QWidget):

    def __init__(
        self,
        data_manager,
        app_signals,
        translations
        ):
        super().__init__()

        self.data_manager = data_manager
        self.app_signals = app_signals

        self.tr = translations

        self.init_ui()

    def init_ui(self):

        # Hauptlayout
        main_layout = QVBoxLayout()

        # --------------------------------------
        # Header
        # --------------------------------------

        header_layout = QHBoxLayout()

        title = QLabel(self.tr("material.title"))
        title.setObjectName("title")

        self.rubber_button = QPushButton(self.tr("material.rubberTab"))
        self.rubber_button.setCheckable(True)
        self.rubber_button.setFixedSize(70, 30)
        self.rubber_button.setObjectName("tabButton")
        self.rubber_button.setChecked(True)

        self.blade_button = QPushButton(self.tr("material.bladeTab"))
        self.blade_button.setCheckable(True)
        self.blade_button.setFixedSize(70, 30)
        self.blade_button.setObjectName("tabButton")
        self.blade_button.setChecked(False)

        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.rubber_button)
        header_layout.addWidget(self.blade_button)

        main_layout.addLayout(header_layout)

        # Trennlinie

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        main_layout.addWidget(line)

        # --------------------------------------
        # Seiten
        # --------------------------------------

        self.stack = QStackedWidget()

        self.rubber_tab = RubberTab(
            self.data_manager,
            self.app_signals,
            self.tr
        )

        self.blade_tab = BladeTab(
            self.data_manager,
            self.app_signals,
            self.tr
        )


        self.stack.addWidget(
            self.rubber_tab
        )

        self.stack.addWidget(
            self.blade_tab
        )

        main_layout.addWidget(self.stack)

        # --------------------------------------
        # Button-Verbindungen
        # --------------------------------------

        self.rubber_button.clicked.connect(
            lambda: (
                self.stack.setCurrentIndex(0),
                self.rubber_button.setChecked(True),
                self.blade_button.setChecked(False),
            )
        )
        
        self.blade_button.clicked.connect(
            lambda: (
                self.stack.setCurrentIndex(1),
                self.blade_button.setChecked(True),
                self.rubber_button.setChecked(False),
            )
        )

        self.setLayout(main_layout)


    def show_rubber_tab(self):
        self.rubber_button.click()


    def show_blade_tab(self):
        self.blade_button.click()