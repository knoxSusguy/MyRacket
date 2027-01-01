from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QFrame,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
)

from models.racket import Racket
from ui.dialogs.message_box import show_warning


class EditRacketDialog(QDialog):

    def __init__(
        self,
        racket,
        data_manager,
        translations,
        parent=None
    ):
        super().__init__(parent)

        self.racket = racket
        self.data_manager = data_manager
        self.tr = translations

        self.setWindowTitle(self.tr("editRacket.windowTitle"))
        self.resize(500, 600)

        self.init_ui()

    def init_ui(self):

        main_layout = QVBoxLayout()

        # Titel
        title = QLabel(self.tr("editRacket.header.title"))
        title.setObjectName("title")

        main_layout.addWidget(title)

        # Trennlinie
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        main_layout.addWidget(line)

        # Name / Bezeichnung
        name_label = QLabel(self.tr("editRacket.field.name"))

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText(
            self.tr("editRacket.field.namePlaceholder")
        )

        self.name_input.setText(
            self.racket.name
        )


        # Holz
        blade_label = QLabel(self.tr("editRacket.field.blade"))

        self.blade_sel = QComboBox()
        for blade in self.data_manager.get_blades():
            self.blade_sel.addItem(
                f"{blade.full_name} ({self.tr(f"editBlade.gripshapeSelection.{blade.gripshape}")})", # non-seperate i18n translation
                blade.id
            )

        self.blade_sel.setCurrentIndex(
            self.blade_sel.findData(self.racket.blade_id)               
        )

        # VH-Belag
        fh_rubber_label = QLabel(self.tr("editRacket.field.forehandRubber"))

        self.fh_rubber_sel = QComboBox()
        for rubber in self.data_manager.get_rubbers():
            self.fh_rubber_sel.addItem(
                f"{rubber.full_name} ({self.tr(f"rubberTab.colorSelection.{rubber.color}")})",
                rubber.id
            )

        self.fh_rubber_sel.setCurrentIndex(
            self.fh_rubber_sel.findData(self.racket.forehand_rubber_id)               
        )

        self.fh_rubber_sel.currentIndexChanged.connect(
            self.update_rubber_selection
        )

        # RH-Belag
        bh_rubber_label = QLabel(self.tr("editRacket.field.backhandRubber"))

        self.bh_rubber_sel = QComboBox()
        for rubber in self.data_manager.get_rubbers():
            self.bh_rubber_sel.addItem(
                f"{rubber.full_name} ({self.tr(f"rubberTab.colorSelection.{rubber.color}")})",
                rubber.id
            )

        self.bh_rubber_sel.setCurrentIndex(
            self.bh_rubber_sel.findData(self.racket.backhand_rubber_id)               
        )

        self.bh_rubber_sel.currentIndexChanged.connect(
            self.update_rubber_selection
        )


        # Notizen
        notes_label = QLabel(self.tr("editRacket.field.notes"))

        self.notes_input = QTextEdit()
        self.notes_input.setMinimumHeight(100)
        self.notes_input.setMaximumHeight(150)

        self.notes_input.setText(
            self.racket.notes
        )

        # Speichern Button
        self.save_button = QPushButton(
            self.tr("editRacket.button.save")
        )
        self.save_button.clicked.connect(
            self.save_racket
        )

        # Cancel-Button
        self.cancel_button = QPushButton(
            self.tr("editRacket.button.cancel")
        )
        self.cancel_button.clicked.connect(
            self.reject
        )

        # Layout

        main_layout.addWidget(name_label)
        main_layout.addWidget(self.name_input)

        main_layout.addWidget(blade_label)
        main_layout.addWidget(self.blade_sel)

        main_layout.addWidget(fh_rubber_label)
        main_layout.addWidget(self.fh_rubber_sel)

        main_layout.addWidget(bh_rubber_label)
        main_layout.addWidget(self.bh_rubber_sel)

        main_layout.addWidget(notes_label)
        main_layout.addWidget(self.notes_input)

        main_layout.addStretch()

        main_layout.addWidget(self.save_button)
        main_layout.addWidget(self.cancel_button)

        self.setLayout(main_layout)


    def save_racket(self):

        self.edited_racket = Racket(
            id=self.racket.id,
            name=self.name_input.text(),

            blade_id=self.blade_sel.currentData(),

            forehand_rubber_id=self.fh_rubber_sel.currentData(),
            backhand_rubber_id=self.bh_rubber_sel.currentData(),

            notes=self.notes_input.toPlainText()
        )

        # check data existence
        name = self.edited_racket.name

        if not name:
            show_warning(
                self,
                self.tr,
                self.tr("editRacket.validation.name.title"),
                self.tr("editRacket.validation.name.text")
            )

            return       

        # Check double use
        if self.edited_racket.forehand_rubber_id == self.edited_racket.backhand_rubber_id:
            show_warning(
                self,
                self.tr,
                self.tr("editRacket.validation.rubberSelection.title"),
                self.tr("editRacket.validation.rubberSelection.text")
            )

            return

        print(self.edited_racket)

        self.accept()


    def update_rubber_selection(self):

        fh_id = self.fh_rubber_sel.currentData()
        bh_id = self.bh_rubber_sel.currentData()

        # Zuerst alles wieder aktivieren
        for index in range(self.fh_rubber_sel.count()):

            self.fh_rubber_sel.model().item(
                index
            ).setEnabled(True)

            self.bh_rubber_sel.model().item(
                index
            ).setEnabled(True)

        # Aktuelle Rückhand-Auswahl in Vorhand deaktivieren
        for index in range(self.fh_rubber_sel.count()):

            if self.fh_rubber_sel.itemData(index) == bh_id:

                self.fh_rubber_sel.model().item(
                    index
                ).setEnabled(False)

        # Aktuelle Vorhand-Auswahl in Rückhand deaktivieren
        for index in range(self.bh_rubber_sel.count()):

            if self.bh_rubber_sel.itemData(index) == fh_id:

                self.bh_rubber_sel.model().item(
                    index
                ).setEnabled(False)