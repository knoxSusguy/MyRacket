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

from ui.elements.help_dialog import label_help
from ui.dialogs.message_box import show_warning


class EditBladeDialog(QDialog):

    def __init__(
        self,
        blade,
        translations,
        parent=None
    ):
        super().__init__(parent)

        self.blade = blade
        self.tr = translations

        self.setWindowTitle(self.tr("editBlade.windowTitle"))
        self.resize(500, 400)

        self.init_ui()

    def init_ui(self):

        main_layout = QVBoxLayout()

        # Titel
        title = QLabel(self.tr("editBlade.header.title"))
        title.setObjectName("title")

        main_layout.addWidget(title)

        # Trennlinie
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        main_layout.addWidget(line)

        # Hersteller
        manufacturer_label = QLabel(
            self.tr("editBlade.field.manufacturer")
        )

        self.manufacturer_input = QLineEdit()
        self.manufacturer_input.setText(
            self.blade.manufacturer
        )

        # Name
        name_label = QLabel(
            self.tr("editBlade.field.name")
        )

        self.name_input = QLineEdit()
        self.name_input.setText(
            self.blade.name
        )

        # Griffform
        gripshape_label = label_help("gripshape", self.tr)

        self.gripshape_input = QComboBox()
        self.gripshape_input.addItem(
            self.tr("editBlade.gripshapeSelection.straight"),
            "straight"
        )
        self.gripshape_input.addItem(
            self.tr("editBlade.gripshapeSelection.concave"),
            "concave"
        )
        self.gripshape_input.addItem(
            self.tr("editBlade.gripshapeSelection.anatomical"),
            "anatomical"
        )
        self.gripshape_input.addItem(
            self.tr("editBlade.gripshapeSelection.penholder"),
            "penholder"
        )
        self.gripshape_input.addItem(
            self.tr("editBlade.gripshapeSelection.other"),
            "other"
        )

            
        self.gripshape_input.setCurrentIndex(
            self.gripshape_input.findData(self.blade.gripshape)               
        )

        # Notizen
        notes_label = QLabel(
            self.tr("editBlade.field.notes")
        )

        self.notes_input = QTextEdit()
        self.notes_input.setText(
            self.blade.notes
        )
        self.notes_input.setMinimumHeight(100)
        self.notes_input.setMaximumHeight(150)

        # Speichern Button
        self.save_button = QPushButton(
            self.tr("editBlade.button.save")
        )
        self.save_button.clicked.connect(
            self.save_changes
        )

        # Cancel-Button
        self.cancel_button = QPushButton(
            self.tr("editBlade.button.cancel")
        )
        self.cancel_button.clicked.connect(
            self.reject
        )

        # Layout
        main_layout.addWidget(manufacturer_label)
        main_layout.addWidget(self.manufacturer_input)

        main_layout.addWidget(name_label)
        main_layout.addWidget(self.name_input)

        main_layout.addLayout(gripshape_label)
        main_layout.addWidget(self.gripshape_input)

        main_layout.addWidget(notes_label)
        main_layout.addWidget(self.notes_input)

        main_layout.addWidget(self.save_button)
        main_layout.addWidget(self.cancel_button)

        self.setLayout(main_layout)

    def save_changes(self):

        self.blade.manufacturer = (
            self.manufacturer_input.text()
        )

        self.blade.name = (
            self.name_input.text()
        )

        self.blade.gripshape = (
            self.gripshape_input.currentData()
        )

        self.blade.notes = (
            self.notes_input.toPlainText()
        )

        # check data existence
        manufacturer = self.blade.manufacturer
        name = self.blade.name

        if not manufacturer and not name:
            return

        elif not manufacturer and name:
            show_warning(
                self,
                self.tr,
                self.tr("editBlade.validation.manufacturer.title"),
                self.tr("editBlade.validation.manufacturer.text")
            )

            return

        elif manufacturer and not name:
            show_warning(
                self,
                self.tr,
                self.tr("editBlade.validation.name.title"),
                self.tr("editBlade.validation.name.text")
            )

            return
        

        self.accept()