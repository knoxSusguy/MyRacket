from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QPixmap
from PySide6.QtWidgets import QDialog, QHBoxLayout, QLabel, QPushButton, QVBoxLayout


class HelpDialog(QDialog):

    def __init__(
        self,
        title: str,
        description: str,
        translations,
        image_path: str | None = None,
        popup_size: (int, int)| None = None, # type: ignore
        parent=None
    ):
        super().__init__(parent)

        self.setWindowTitle(title)
        self.setWindowIcon(QIcon("assets/icons/myracket.ico"))
        if popup_size:
            width, height = popup_size
            self.resize(width, height)

        main_layout = QVBoxLayout()

        # Überschrift
        title_label = QLabel(title)
        title_label.setObjectName("helpTitle")
        main_layout.addWidget(title_label)

        if image_path:
            main_layout.addSpacing(10)

        else:
            main_layout.addSpacing(3)
        # Bild (optional)
        if image_path:

            image_file = Path(image_path)

            if image_file.exists():

                image_label = QLabel()

                pixmap = QPixmap(str(image_file))

                image_label.setPixmap(
                    pixmap.scaled(
                        350,
                        250,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation
                    )
                )

                image_label.setAlignment(Qt.AlignmentFlag.AlignLeft)

                main_layout.addWidget(image_label)


        # Beschreibung
        description_label = QLabel(description)
        description_label.setWordWrap(True)
        description_label.setObjectName("description")

        main_layout.addWidget(description_label)
        main_layout.addSpacing(8)
        main_layout.addStretch()

        # Button-Leiste
        button_layout = QHBoxLayout()
        #button_layout.addStretch()

        close_button = QPushButton(translations("helpDialog.closeButton"))
        close_button.setFixedSize(180, 23)
        close_button.setObjectName("helpCloseButton")
        close_button.clicked.connect(self.accept)

        button_layout.addWidget(close_button)

        main_layout.addLayout(button_layout)

        self.setLayout(main_layout)

        # Apply Style sheet
        self.setStyleSheet("""
            QDialog {
                background-color: #1e1e1e;
                color: white;
            }

                QLabel {
                color: white;
            }

            QLabel#helpTitle {
                font-size: 17px;
                font-weight: bold;
            }

            QLabel#description {
                font-size: 13px;
            }

            QPushButton#helpCloseButton {
            background-color: #2d2d2d;
            color: white;
            border: none;
            padding-bottom: 2px;
            border-radius: 8px;
            font-weight: bold;
            }

            QPushButton#helpCloseButton:hover {
            background-color: #404040;
            }
        """)

# Hilfsfunktion zum Erstellen eines Hilfe-Buttons

def create_help_button(
    title,
    description,
    translations,
    image_path=None,
    popup_size=None
):
    button = QPushButton("i")
    button.setFixedSize(16, 16)
    button.setObjectName("helpButton")
    button.setStyleSheet("""
        QPushButton#helpButton {
            background-color: #2d2d2d;
            color: white;
            border: none;
            padding-bottom: 2px;
            border-radius: 10px;
            font-weight: bold;
            }

        QPushButton#helpButton:hover {
            background-color: #404040;
            }
        """)

    def show_help():

        dialog = HelpDialog(
            title=title,
            description=description,
            translations=translations,
            image_path=image_path,
            popup_size=popup_size
        )

        dialog.exec()

    button.clicked.connect(show_help)

    return button

# Hilfsfunktion zum Erstellen eines Sub-Layouts für ein Label
def create_label_with_help(
        label_text,
        help_title,
        help_text,
        help_image_path,
        popup_size_in,
        translations
    ):
    layout=QHBoxLayout()

    layout.addWidget(QLabel(label_text))

    layout.addWidget(
        create_help_button(
            title=help_title,
            description=help_text,
            translations=translations,
            image_path=help_image_path,
            popup_size=popup_size_in
        )
    )

    layout.addStretch()

    return layout


def label_help(help_type, tr):

    # Avoid possible unbound return vars 
    label_text = ""
    help_title = ""
    help_text = ""
    help_image_path = None
    popup_size = None

    if help_type == "sponge_thickness":

        label_text = tr("helpDialog.spongeThickness.labelText")
        help_title = tr("helpDialog.spongeThickness.helpTitle")
        help_text = tr("helpDialog.spongeThickness.helpText")
        help_image_path = tr("helpDialog.spongeThickness.helpImagePath")
        popup_size = None

    elif help_type == "rubber_color":

        label_text = tr("helpDialog.rubberColor.labelText")
        help_title = tr("helpDialog.rubberColor.helpTitle")
        help_text = tr("helpDialog.rubberColor.helpText")
        help_image_path = None
        popup_size = (235, 200)

    elif help_type == "gripshape":

        label_text = tr("helpDialog.gripshape.labelText")
        help_title = tr("helpDialog.gripshape.helpTitle")
        help_text = ""
        help_image_path = tr("helpDialog.gripshape.helpImagePath")
        popup_size = None

    elif help_type == "export_json":

        label_text = tr("helpDialog.exportJson.labelText")
        help_title = tr("helpDialog.exportJson.helpTitle")
        help_text = tr("helpDialog.exportJson.helpText")
        help_image_path = None
        popup_size = (475, 150)

    elif help_type == "import_json":

        label_text = tr("helpDialog.importJson.labelText")
        help_title = tr("helpDialog.importJson.helpTitle")
        help_text = tr("helpDialog.importJson.helpText")
        help_image_path = None
        popup_size = (475, 150)

    elif help_type == "export_csv":

        label_text = tr("helpDialog.exportCsv.labelText")
        help_title = tr("helpDialog.exportCsv.helpTitle")
        help_text = tr("helpDialog.exportCsv.helpText")
        help_image_path = None
        popup_size = (475, 150)

    return create_label_with_help(
        label_text,
        help_title,
        help_text,
        help_image_path,
        popup_size,
        tr
    )


def label_help_manual(
        label_text,
        help_title,
        help_text,
        help_image_path,
        popup_size_in,
        translations
    ):
    return create_label_with_help(
        label_text,
        help_title,
        help_text,
        help_image_path,
        popup_size_in,
        translations
    )
