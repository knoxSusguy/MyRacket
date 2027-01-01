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

from models.blade import Blade
from ui.dialogs.blade_details_dialog import BladeDetailsDialog
from ui.dialogs.edit_blade_dialog import EditBladeDialog
from ui.dialogs.message_box import ask_question, show_warning
from ui.elements.help_dialog import label_help


class BladeTab(QWidget):

    def __init__(self, data_manager, app_signals, translations):
        super().__init__()

        #  Data Manager
        self.data_manager = data_manager
        self.app_signals = app_signals

        self.tr = translations

        self.init_ui()

        self.refresh_blade_list()

    def init_ui(self):

        main_layout = QVBoxLayout()

        # Titel
        title = QLabel(self.tr("bladeTab.title"))
        title.setObjectName("title")

        main_layout.addWidget(title)

        # Trennlinie
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        main_layout.addWidget(line)

        # Hersteller
        manufacturer_label = QLabel(self.tr("bladeTab.manufacturerLabel"))

        self.manufacturer_input = QLineEdit()
        self.manufacturer_input.setPlaceholderText(
            self.tr("bladeTab.manufacturerInputPlaceholder")
        )

        # Name
        name_label = QLabel(self.tr("bladeTab.nameLabel"))

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText(
            self.tr("bladeTab.nameInputPlaceholder")
        )

        # Farbe
        gripshape_label = label_help("gripshape", self.tr)

        self.gripshape_input = QComboBox()
        self.gripshape_input.addItem(
            self.tr("bladeTab.gripshapeSelection.straight"),
            "straight"
        )
        self.gripshape_input.addItem(
            self.tr("bladeTab.gripshapeSelection.concave"),
            "concave"
        )
        self.gripshape_input.addItem(
            self.tr("bladeTab.gripshapeSelection.anatomical"),
            "anatomical"
        )
        self.gripshape_input.addItem(
            self.tr("bladeTab.gripshapeSelection.penholder"),
            "penholder"
        )
        self.gripshape_input.addItem(
            self.tr("bladeTab.gripshapeSelection.other"),
            "other"
        )

        # Speichern Button
        self.save_button = QPushButton(
            self.tr("bladeTab.saveBladeButton")
        )
        self.save_button.clicked.connect(
            self.save_blade
        )

        main_layout.addWidget(manufacturer_label)
        main_layout.addWidget(self.manufacturer_input)

        main_layout.addWidget(name_label)
        main_layout.addWidget(self.name_input)

        main_layout.addLayout(gripshape_label)
        main_layout.addWidget(self.gripshape_input)

        main_layout.addWidget(self.save_button)

        # Zweite Trennlinie
        line2 = QFrame()
        line2.setFrameShape(QFrame.Shape.HLine)

        main_layout.addWidget(line2)

        # Liste
        list_label = QLabel(self.tr("bladeTab.listTitle"))

        self.blade_list = QListWidget()
        self.blade_list.itemDoubleClicked.connect(
            self.show_blade_details
        )

        main_layout.addWidget(list_label)
        main_layout.addWidget(self.blade_list)

        # Context Menu
        self.blade_list.setContextMenuPolicy(
            Qt.ContextMenuPolicy.CustomContextMenu
        )
        self.blade_list.customContextMenuRequested.connect(
            self.show_context_menu
        )

        self.setLayout(main_layout)


    # -- Speicher-Logik --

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

    def save_blade(self):

        manufacturer = self.check_manufacturer(self.manufacturer_input.text())
        name = self.name_input.text()
        gripshape = self.gripshape_input.currentData()

        blade = Blade(
            id=self.data_manager.get_next_blade_id(),
            manufacturer=manufacturer,
            name=name,
            gripshape=gripshape
        )

        # check data existence
        if not manufacturer and not name:
            return

        error_message = None
        if not manufacturer and name:
            error_message = self.tr(
                "bladeTab.warningInvalid.text.manufacturer"
            )
        elif manufacturer and not name:
            error_message = self.tr(
                "bladeTab.warningInvalid.text.name"
            )

        if error_message:
            show_warning(
                self,
                self.tr,
                self.tr("bladeTab.warningInvalid.title"),
                error_message
            )

            return

        self.data_manager.add_blade(blade)

        self.refresh_blade_list()
        # empty the input fields
        self.manufacturer_input.clear()
        self.name_input.clear()
        self.gripshape_input.setCurrentIndex(0)

    def refresh_blade_list(self):

        self.blade_list.clear()
        blades = self.data_manager.get_blades()

        for blade in blades:

            item_text = (
                f"{blade.manufacturer} "
                f"{blade.name} "
                f"({self.tr(f"bladeTab.gripshapeSelection.{blade.gripshape}")})"
            )

            item = QListWidgetItem(item_text)

            item.setData(
                Qt.ItemDataRole.UserRole,
                blade.id
                )

            self.blade_list.addItem(item)

    def delete_blade(self):

        item = self.blade_list.currentItem()

        blade_id = item.data(
            Qt.ItemDataRole.UserRole
        )

        # Nichts ausgewählt
        if item is None:
            return

        # Usage check
        if self.data_manager.blade_in_use(
            blade_id
        ):

            show_warning(
                self,
                self.tr,
                self.tr("bladeTab.deleteBlocked.title"),
                f"{self.tr("bladeTab.deleteBlocked.text")} '{self.data_manager.blade_in_use(blade_id)}'."
            )

            return

        # Else: proceed
        answer = ask_question(
            self,
            self.tr,
            self.tr("bladeTab.confirmationDelete.title"),
            self.tr("bladeTab.confirmationDelete.text")
        )

        if answer != QMessageBox.StandardButton.Yes:
            return


        self.data_manager.delete_blade(
            blade_id
        )

        self.refresh_blade_list()

    def show_blade_details(self, item):

        blade_id = item.data(
            Qt.ItemDataRole.UserRole
        )
        rubber = self.data_manager.get_blade_by_id(blade_id)

        dialog = BladeDetailsDialog(
            rubber,
            self.tr,
            self.data_manager,
            self
        )
        dialog.exec()


    def edit_blade(self):

        item = self.blade_list.currentItem()

        if not item:
            return

        blade_id = item.data(
            Qt.ItemDataRole.UserRole
        )

        blade = self.data_manager.get_blade_by_id(
            blade_id
        )

        dialog = EditBladeDialog(
            blade,
            self.tr,
            self
        )

        if dialog.exec():

            self.data_manager.update_blade(
                blade
            )

            self.app_signals.blade_updated.emit()

            self.refresh_blade_list()

    # Context Menu
    def show_context_menu(self, position):

        item = self.blade_list.itemAt(position)

        if item is None:
            return

        menu = QMenu(self)


        view_details_action = menu.addAction(
            self.tr("bladeTab.contextMenu.details")
        )

        menu.addSeparator()

        edit_action = menu.addAction(
            self.tr("bladeTab.contextMenu.edit")
        )
        delete_action = menu.addAction(
            self.tr("bladeTab.contextMenu.delete")
        )


        action = menu.exec(
            self.blade_list.mapToGlobal(position)
        )

        if action == view_details_action:
            menu.close()
            self.show_blade_details(item)

        if action == delete_action:
            menu.close()
            self.delete_blade()

        if action == edit_action:
            menu.close()
            self.edit_blade()
        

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

            QMenu::separator {
                height: 1px;
                background: #3f3f46;
                margin: 4px 8px 4px 8px;
            }
        """)