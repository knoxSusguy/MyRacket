from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from ui.elements.statistics_card import StatsCard


class StatisticsPage(QWidget):
    def __init__(self, data_manager, settings_manager, app_signals, translations):
        super().__init__()

        self.data_manager = data_manager
        self.settings_manager = settings_manager

        self.app_signals = app_signals

        self.tr = translations

        self.init_ui()

        self.refresh_rackets()


    def init_ui(self):

        main_layout = QVBoxLayout()

        # Header
        header_layout = QHBoxLayout()

        title = QLabel(self.tr("statistics.title"))
        title.setObjectName("title")

        header_layout.addWidget(title)
        header_layout.addStretch()

        # separator
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        # Scroll Area

        self.scroll_area = QScrollArea()

        self.scroll_area.setWidgetResizable(
            True
        )

        self.scroll_content = QWidget()

        self.cards_layout = QGridLayout()

        self.cards_layout.setSpacing(15)

        self.scroll_content.setLayout(
            self.cards_layout
        )

        self.scroll_area.setWidget(
            self.scroll_content
        )

        # add elements to layout
        main_layout.addLayout(header_layout)
        main_layout.addWidget(line)
        main_layout.addWidget(
            self.scroll_area
        )
        main_layout.addStretch()

        # apply layout
        self.setLayout(main_layout)


    # refresh card
    def refresh_rackets(self):

        while self.cards_layout.count():

            item = self.cards_layout.takeAt(0)

            if item is None:

                continue

            widget = item.widget()

            if widget is not None:

                widget.deleteLater()

        row = 0
        column = 0

        for racket in self.data_manager.get_rackets():

            card = StatsCard(
                 self,
                 self.data_manager,
                 self.settings_manager,
                 self.app_signals,
                 self.tr,
                 "avg_playtime"
            )

            self.cards_layout.setAlignment(
                Qt.AlignmentFlag.AlignTop
                | Qt.AlignmentFlag.AlignLeft
            )

            self.cards_layout.setSpacing(20)

            self.cards_layout.addWidget(
                card,
                row,
                column
            )
        
            column += 1

            if column >= 3:

                column = 0
                row += 1