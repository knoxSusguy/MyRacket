import subprocess
import sys

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from ui.dialogs.message_box import ask_question, create_information_box
from ui.elements.help_dialog import label_help


class SettingsPage(QWidget):
    def __init__(
        self,
        settings_manager,
        data_manager,
        backup_manager,
        app_signals,
        translations
        ):
        super().__init__()

        self.settings_manager = settings_manager
        self.data_manager = data_manager
        self.backup_manager = backup_manager
        self.app_signals = app_signals
        self.tr = translations

        main_layout = QVBoxLayout()

        # Header

        header_layout = QHBoxLayout()

        title = QLabel(self.tr("settings.page.title"))
        title.setObjectName("title")

        header_layout.addWidget(title)
        header_layout.addStretch()

        main_layout.addLayout(
            header_layout
        )

        # -------------------
        # Separator
        # -------------------

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        main_layout.addWidget(line)

        # Username

        username_label = QLabel(
            self.tr("settings.username.label")
        )

        self.username_input = QLineEdit()

        self.username_input.setPlaceholderText(
            self.tr("settings.username.placeholder")
        )

        self.username_input.setText(
            self.settings_manager
            .get_username()
        )

        main_layout.addWidget(
            username_label
        )

        main_layout.addWidget(
            self.username_input
        )

        # Language

        language_label = QLabel(self.tr("settings.language.label"))

        self.language_sel = QComboBox()
        self.language_sel.addItem("Deutsch", "de")
        self.language_sel.addItem("English", "en")
        self.language_sel.addItem("Français", "fr")

        current_language = self.settings_manager.get_language()
        language_index = self.language_sel.findData(current_language)
        
        if language_index < 0:
            raise ValueError(f"Unsupported language: {current_language}")
        self.language_sel.setCurrentIndex(language_index)

        main_layout.addWidget(
            language_label
        )

        main_layout.addWidget(
            self.language_sel
        )

        # Save

        save_button = QPushButton(
            self.tr("settings.upperPart.saveButton")
        )

        save_button.clicked.connect(
            self.save_settings
        )

        main_layout.addSpacing(8)

        main_layout.addWidget(
            save_button
        )


        # -------------------
        # Separator
        # -------------------

        line_seperator = QFrame()
        line_seperator.setFrameShape(QFrame.Shape.HLine)
        line_seperator.setFixedHeight(2)

        line_seperator.setStyleSheet("""
            background-color: #333333;
                border: none;
        """)

        main_layout.addSpacing(14)
        main_layout.addWidget(line_seperator)
        main_layout.addSpacing(8)


        # -- Export / Import ---

        # JSON
        export_data_label = label_help("export_json", self.tr)

        export_data_button = QPushButton(
            self.tr("settings.exportJson.buttonText")
        )
        export_data_button.setFixedSize(120, 45)
        export_data_button.setObjectName("SettingsButton")

        export_data_button.clicked.connect(
            self.backup_manager.export_json
        )

        main_layout.addLayout(
            export_data_label
        )

        main_layout.addWidget(
            export_data_button
        )

        # -----

        import_data_label = label_help("import_json", self.tr)

        import_data_button = QPushButton(
            self.tr("settings.importJson.buttonText")
        )
        import_data_button.setFixedSize(120, 45)
        import_data_button.setObjectName("SettingsButton")

        import_data_button.clicked.connect(
            self.import_from_json
        )

        main_layout.addLayout(
            import_data_label
        )

        main_layout.addWidget(
            import_data_button
        )

        # CSV
        export_material_label = label_help("export_csv", self.tr)

        export_material_button = QPushButton(
            self.tr("settings.exportCsv.buttonText")
        )
        export_material_button.setFixedSize(120, 45)
        export_material_button.setObjectName("SettingsButton")

        export_material_button.clicked.connect(
            self.backup_manager.export_csv
        )

        main_layout.addLayout(
            export_material_label
        )

        main_layout.addWidget(
            export_material_button
        )


        # Reset

        reset_label = QLabel(
            self.tr("settings.reset.label")
        )

        reset_button = QPushButton(
            self.tr("settings.reset.buttonText")
        )
        reset_button.setFixedSize(120, 45)
        reset_button.setObjectName("SettingsButton")

        reset_button.clicked.connect(
            self.reset_program
        )

        main_layout.addWidget(
            reset_label
        )

        main_layout.addWidget(
            reset_button
        )


        main_layout.addStretch()

        # Apply layout

        self.setLayout(main_layout)


    # Methods

    def save_settings(self):

        # username
        self.settings_manager.set_username(
            self.username_input.text()
            .strip()
        )
        self.app_signals.username_changed.emit()


        # language
        self.change_language(self.language_sel.currentData())


    def reset_program(self):

        answer = ask_question(
            self,
            self.tr,
            self.tr("settings.reset.confirmation.title"),
            self.tr("settings.reset.confirmation.text")
        )
        
        if answer != QMessageBox.StandardButton.Yes:
            return

        # delete data and setttings

        self.settings_manager.reset_settings()
        self.data_manager.reset_data()

        print(self.tr("settings.reset.log.completed"))

        # set input fields back to placeholder text

        self.username_input.setText(
            self.settings_manager
            .get_username()
        )

        # restart program to apply data and settings loss without errors

        print(self.tr("settings.reset.log.restarting"))

        subprocess.Popen(
            [sys.executable] + sys.argv
        )

        QApplication.quit()


    def import_from_json(self):

        try:
            self.backup_manager.import_json()

            self.username_input.setText(
                self.settings_manager.get_username()
            )

            msg = create_information_box(
                self,
                self.tr,
                self.tr("settings.import.success.title"),
                self.tr("settings.import.success.text")
            )
            msg.setWindowIcon(
                QIcon(
                    "assets/icons/myracket.ico"
                )
            )
            msg.exec()

            subprocess.Popen(
                [sys.executable] + sys.argv
            )

            QApplication.quit()

        except FileNotFoundError:
            return


    def change_language(self, language: str):

        if language not in ("de", "en", "fr"):
            raise ValueError(f"Unsupported language: {language}")

        if language == self.settings_manager.get_language():
            return

        self.settings_manager.set_language(language)

        # Restart to rebuild UI and init language
        subprocess.Popen(
            [sys.executable] + sys.argv
        )

        QApplication.quit()


