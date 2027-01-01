import json

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMenu,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from models.rubber import Rubber
from ui.dialogs.edit_rubber_dialog import EditRubberDialog
from ui.dialogs.message_box import ask_question, show_warning
from ui.dialogs.rubber_details_dialog import RubberDetailsDialog
from ui.elements.help_dialog import label_help


class RubberTab(QWidget):

    def __init__(self, data_manager, app_signals, translations):
        super().__init__()

        #  Data Manager
        self.data_manager = data_manager
        self.app_signals = app_signals

        self.tr = translations

        self.init_ui()

        self.refresh_rubber_list()

    def init_ui(self):

        main_layout = QVBoxLayout()

        # Titel
        title = QLabel(self.tr("rubberTab.title"))
        title.setObjectName("title")

        main_layout.addWidget(title)

        # Trennlinie
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        main_layout.addWidget(line)

        # Hersteller
        manufacturer_label = QLabel(self.tr("rubberTab.manufacturerLabel"))

        self.manufacturer_input = QLineEdit()
        self.manufacturer_input.setPlaceholderText(self.tr("rubberTab.manufacturerInputPlaceholder"))

        # Name
        name_label = QLabel(self.tr("rubberTab.nameLabel"))

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText(self.tr("rubberTab.nameInputPlaceholder"))

        # Schwammdicke
        sponge_thickness_label = label_help("sponge_thickness", self.tr)

        self.sponge_thickness_input = QLineEdit()
        self.sponge_thickness_input.setPlaceholderText(
            self.tr("rubberTab.spongeThicknessInputPlaceholder")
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


        # Speichern Button
        self.save_button = QPushButton(
            self.tr("rubberTab.saveRubberButton")
        )
        self.save_button.clicked.connect(
            self.save_rubber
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

        main_layout.addWidget(self.save_button)

        # Zweite Trennlinie
        line2 = QFrame()
        line2.setFrameShape(QFrame.Shape.HLine)

        main_layout.addWidget(line2)

        # Liste
        list_label = QLabel(self.tr("rubberTab.listTitle"))

        self.rubber_list = QListWidget()
        self.rubber_list.itemDoubleClicked.connect(
            self.show_rubber_details
        )

        main_layout.addWidget(list_label)
        main_layout.addWidget(self.rubber_list)

        # Context Menu
        self.rubber_list.setContextMenuPolicy(
            Qt.ContextMenuPolicy.CustomContextMenu
        )
        self.rubber_list.customContextMenuRequested.connect(
            self.show_context_menu
        )

        self.setLayout(main_layout)

    # -- Data-Logik --

    def check_manufacturer(self, text: str) -> str:
        key = text.strip().lower()

        with open(
            "data/manufacturers.json",
            "r",
            encoding="utf-8"
        ) as file:

            manufacturers = json.load(file)

        return manufacturers["manufacturers"].get(
            key,
            text
        )

    def normalize_sponge_thickness(self, text: str):

        text = text.strip()

        if not text:
            return None

        text = text.upper()

        if text == "OX":
            return "OX"

        if text == "MAX":
            return "MAX"

        text = text.replace(",", ".")

        try:
            return str(float(text))

        except ValueError:
            return None

    def save_rubber(self):

        manufacturer = self.check_manufacturer(self.manufacturer_input.text())
        name = self.name_input.text()
        color = self.color_input.currentData()
        sponge_thickness = self.normalize_sponge_thickness(self.sponge_thickness_input.text())

        # check data existence
        if not manufacturer and not name and not sponge_thickness:
            return

        error_message = None
        if not manufacturer and not name:
            error_message = self.tr(
                "rubberTab.warningInvalid.text.manufacturerAndName"
            )
        elif not manufacturer:
            error_message = self.tr(
                "rubberTab.warningInvalid.text.manufacturer"
            )
        elif not name:
            error_message = self.tr("rubberTab.warningInvalid.text.name")
        elif not sponge_thickness:
            error_message = self.tr(
                "rubberTab.warningInvalid.text.spongeThickness"
            )

        if error_message:
            show_warning(
                self,
                self.tr,
                self.tr("rubberTab.warningInvalid.title"),
                error_message
            )

            return

        rubber = Rubber(
            id=self.data_manager.get_next_rubber_id(),
            manufacturer=manufacturer,
            name=name,
            color=color,
            sponge_thickness=sponge_thickness # type: ignore
        )

        self.data_manager.add_rubber(rubber)

        self.refresh_rubber_list()
        # empty the input fields
        self.manufacturer_input.clear()
        self.name_input.clear()
        self.sponge_thickness_input.clear()
        self.color_input.setCurrentIndex(0)


    def refresh_rubber_list(self):

        self.rubber_list.clear()
        rubbers = self.data_manager.get_rubbers()

        for rubber in rubbers:

            item_text = (
                f"{rubber.manufacturer} "
                f"{rubber.name}, "
                f"{rubber.sponge_thickness} "
                f"({self.tr(f"rubberTab.colorSelection.{rubber.color}")})"
            )

            item = QListWidgetItem(item_text)

            item.setData(
                Qt.ItemDataRole.UserRole,
                rubber.id
                )

            self.rubber_list.addItem(item)


    def show_rubber_details(self, item):

        rubber_id = item.data(
            Qt.ItemDataRole.UserRole
        )
        rubber = self.data_manager.get_rubber_by_id(rubber_id)

        dialog = RubberDetailsDialog(
            rubber,
            self.tr,
            self.data_manager,
            self
        )
        dialog.exec()


    def edit_rubber(self):

        item = self.rubber_list.currentItem()

        if not item:
            return

        rubber_id = item.data(
            Qt.ItemDataRole.UserRole
        )

        rubber = (
            self.data_manager.get_rubber_by_id(rubber_id)
        )


        dialog = EditRubberDialog(
            rubber,
            self.tr,
            self
        )

        if dialog.exec():

            self.data_manager.update_rubber(
                rubber
            )

            self.app_signals.rubber_updated.emit()


            self.refresh_rubber_list()



    def delete_rubber(self):

        item = self.rubber_list.currentItem()

        rubber_id = item.data(
            Qt.ItemDataRole.UserRole
        )

        # Nothing selected
        if item is None:
            print("Kein Belag ausgewählt.")
            return
        
        # Usage check
        if self.data_manager.rubber_in_use(
            rubber_id
        ):

            show_warning(
                self,
                self.tr,
                self.tr("rubberTab.deleteBlocked.title"),
                f"{self.tr("rubberTab.deleteBlocked.text")} '{self.data_manager.rubber_in_use(rubber_id)}'."
            )

            return

        # Else: proceed
        answer = ask_question(
            self,
            self.tr,
            self.tr("rubberTab.confirmationDelete.title"),
            self.tr("rubberTab.confirmationDelete.text")
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        self.data_manager.delete_rubber(
            rubber_id
        )

        self.app_signals.rubber_updated.emit()

        self.refresh_rubber_list()


    # Context Menu
    def show_context_menu(self, position):
        print("Kontextmenü", position)

        item = self.rubber_list.itemAt(position)

        if item is None:
            return

        menu = QMenu(self)

        view_details_action = menu.addAction(
            self.tr("rubberTab.contextMenu.details")
        )

        menu.addSeparator()
        
        edit_action = menu.addAction(
            self.tr("rubberTab.contextMenu.edit")
        )
        delete_action = menu.addAction(
            self.tr("rubberTab.contextMenu.delete")
        )


        action = menu.exec(
            self.rubber_list.mapToGlobal(position)
        )

        if action == view_details_action:
            menu.close()
            self.show_rubber_details(item)

        if action == delete_action:
            menu.close()
            self.delete_rubber()

        if action == edit_action:
            menu.close()
            self.edit_rubber()


        # -- Style --
        menu.setStyleSheet("""
            QMenu {
                background-color: #252526;
                color: white;
                border: 1px solid #3f3f46;
            }

            QMenu::item {
                padding: 6px 24px 6px 12px;
            }

            QMenu::item:selected {
                background-color: #404040;
            }

            QMenu::item:hover {
                background-color: #404040;
            }
            QMenu::separator {
                height: 1px;
                background: #3f3f46;
                margin: 4px 8px 4px 8px;
            }
        """)

        
        
        
        
        







