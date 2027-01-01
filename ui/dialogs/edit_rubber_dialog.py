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


class EditRubberDialog(QDialog):

    def __init__(
        self,
        rubber,
        translations,
        parent=None
    ):
        super().__init__(parent)

        self.rubber = rubber
        self.tr = translations

        self.setWindowTitle(self.tr("editRubber.windowTitle"))
        self.resize(500, 400)

        self.init_ui()

    def init_ui(self):

        main_layout = QVBoxLayout()

        # Titel
        title = QLabel(self.tr("editRubber.header.title"))
        title.setObjectName("title")

        main_layout.addWidget(title)

        # Trennlinie
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        main_layout.addWidget(line)

        # Hersteller
        manufacturer_label = QLabel(
            self.tr("editRubber.field.manufacturer")
        )

        self.manufacturer_input = QLineEdit()
        self.manufacturer_input.setText(
            self.rubber.manufacturer
        )

        # Name
        name_label = QLabel(
            self.tr("editRubber.field.name")
        )

        self.name_input = QLineEdit()
        self.name_input.setText(
            self.rubber.name
        )

        # Schwammdicke
        sponge_thickness_label = label_help("sponge_thickness", self.tr)

        self.sponge_thickness_input = QLineEdit()
        self.sponge_thickness_input.setText(
            self.rubber.sponge_thickness
        )

        # Farbe
        color_label = label_help("rubber_color", self.tr)

        self.color_input = QComboBox()
        self.color_input.addItem(
            self.tr("rubberTab.colorSelection.black"),
            "black"
        )
        self.color_input.addItem(
            self.tr("rubberTab.colorSelection.red"),
            "red"
        )
        self.color_input.addItem(
            self.tr("rubberTab.colorSelection.blue"),
            "blue"
        )
        self.color_input.addItem(
            self.tr("rubberTab.colorSelection.green"),
            "green"
        )
        self.color_input.addItem(
            self.tr("rubberTab.colorSelection.purple"),
            "purple"
        )
        self.color_input.addItem(
            self.tr("rubberTab.colorSelection.pink"),
            "pink"
        )
        self.color_input.addItem(
            self.tr("rubberTab.colorSelection.other"),
            "other"
        ) 

        self.color_input.setCurrentIndex(
            self.color_input.findData(self.rubber.color)
        )

        # Notizen
        notes_label = QLabel(
            self.tr("editRubber.field.notes")
        )

        self.notes_input = QTextEdit()
        self.notes_input.setText(
            self.rubber.notes
        )
        self.notes_input.setMinimumHeight(100)
        self.notes_input.setMaximumHeight(150)

        # Speichern Button
        self.save_button = QPushButton(
            self.tr("editRubber.button.save")
        )
        self.save_button.clicked.connect(
            self.save_changes
        )

        # Cancel-Button
        self.cancel_button = QPushButton(
            self.tr("editRubber.button.cancel")
        )
        self.cancel_button.clicked.connect(
            self.reject
        )

        # Layout
        main_layout.addWidget(manufacturer_label)
        main_layout.addWidget(self.manufacturer_input)

        main_layout.addWidget(name_label)
        main_layout.addWidget(self.name_input)

        main_layout.addLayout(sponge_thickness_label)
        main_layout.addWidget(self.sponge_thickness_input)

        main_layout.addLayout(color_label)
        main_layout.addWidget(self.color_input)

        main_layout.addWidget(notes_label)
        main_layout.addWidget(self.notes_input)

        main_layout.addWidget(self.save_button)
        main_layout.addWidget(self.cancel_button)

        self.setLayout(main_layout)

    def save_changes(self):

        self.rubber.manufacturer = (
            self.manufacturer_input.text()
        )

        self.rubber.name = (
            self.name_input.text()
        )

        self.rubber.color = (
            self.color_input.currentData()
        )

        self.rubber.sponge_thickness = (
            self.sponge_thickness_input.text()
        )

        self.rubber.notes = (
            self.notes_input.toPlainText()
        )


        # check data existence
        manufacturer = self.rubber.manufacturer
        name = self.rubber.name
        sponge_thickness = self.rubber.sponge_thickness


        if not manufacturer and not name and not sponge_thickness:
            return

        elif not manufacturer and not name:
            show_warning(
                self,
                self.tr,
                self.tr("editRubber.validation.manufacturerAndName.title"),
                self.tr("editRubber.validation.manufacturerAndName.text")
            )

            return            

        elif not manufacturer and name:
            show_warning(
                self,
                self.tr,
                self.tr("editRubber.validation.manufacturer.title"),
                self.tr("editRubber.validation.manufacturer.text")
            )

            return

        elif manufacturer and not name:
            show_warning(
                self,
                self.tr,
                self.tr("editRubber.validation.name.title"),
                self.tr("editRubber.validation.name.text")
            )

            return

        elif sponge_thickness is None:

            show_warning(
                self,
                self.tr,
                self.tr("editRubber.validation.spongeThickness.title"),
                self.tr("editRubber.validation.spongeThickness.text")
            )

            return


        self.accept()