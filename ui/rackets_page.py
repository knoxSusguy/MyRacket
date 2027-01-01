from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from ui.dialogs.add_playtime_dialog import AddPlaytimeDialog
from ui.dialogs.add_racket_dialog import AddRacketDialog
from ui.dialogs.edit_racket_dialog import EditRacketDialog
from ui.dialogs.message_box import ask_question
from ui.elements.racket_card import RacketCard


class RacketsPage(QWidget):

    def __init__(
        self,
        data_manager,
        settings_manager,
        app_signals,
        translations
        ):
        super().__init__()

        self.data_manager = data_manager
        self.settings_manager = settings_manager
        self.app_signals = app_signals

        self.tr = translations

        # signals connection
        self.app_signals.rubber_updated.connect(
            self.refresh_rackets
        )

        self.app_signals.blade_updated.connect(
            self.refresh_rackets
        )

        self.app_signals.racket_updated.connect(
            self.refresh_rackets
        )

        self.app_signals.active_racket_updated.connect(
            self.refresh_rackets
        )

        self.init_ui()

        self.refresh_rackets()

    def init_ui(self):

        main_layout = QVBoxLayout()

        # -----------------------------
        # Header
        # -----------------------------

        header_layout = QHBoxLayout()

        title = QLabel(self.tr("rackets.title"))
        title.setObjectName("title")

        self.add_button = QPushButton(
            self.tr("rackets.addButton")
        )
        self.add_button.setObjectName("AddButton")
        self.add_button.clicked.connect(
            self.add_racket
        )

        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(
            self.add_button
        )

        main_layout.addLayout(
            header_layout
        )

        # Trennlinie

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        main_layout.addWidget(line)

        # -----------------------------
        # Scroll Area
        # -----------------------------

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

        main_layout.addWidget(
            self.scroll_area
        )

        self.setLayout(main_layout)


    # Add racket function

    def add_racket(self):

        dialog = AddRacketDialog(
            self.data_manager,
            self.tr,
            self
        )

        if dialog.exec():

            self.data_manager.add_racket(
                dialog.created_racket
            )

            self.refresh_rackets()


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

            card = RacketCard(
                 racket,
                 self,
                 self.data_manager,
                 self.settings_manager,
                 self.tr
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


    def edit_racket(self, racket):

        print("Editing:", racket)

        if not racket:
            return

        dialog = EditRacketDialog(
            racket,
            self.data_manager,
            self.tr,
            self
        )

        if dialog.exec():

            self.data_manager.update_racket(
                dialog.edited_racket
            )

            self.app_signals.racket_updated.emit()


    def delete_racket(self, racket):

        # Nothing selected
        if racket is None:
            return

        # Confirmation
        answer = ask_question(
            self,
            self.tr,
            self.tr("racketCard.confirmationDelete.title"),
            self.tr("racketCard.confirmationDelete.text")
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        self.data_manager.delete_racket(
            racket.id
        )

        self.app_signals.racket_updated.emit()


    def set_active_racket(self, racket):

        self.settings_manager.set_active_racket(racket.id)
        self.app_signals.active_racket_updated.emit()

        print("active racket changed")

    def set_inactive_racket(self):

        self.settings_manager.set_active_racket(0)
        self.app_signals.active_racket_updated.emit()

        print("active racket changed")


    def open_add_playtime_dialog(self, racket):

        dialog = AddPlaytimeDialog(
            self.tr,
            self
        )

        if dialog.exec():

            minutes = round(dialog.get_minutes() / 5) * 5

            self.data_manager.add_racket_playtime(
                racket,
                minutes
            )

            self.app_signals.racket_updated.emit()