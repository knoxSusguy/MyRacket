from pathlib import Path

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import (
    QDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
)


class HoverIconButton(QPushButton):

    def __init__(self, normal_icon, hover_icon, parent=None):
        super().__init__(parent)
        self.normal_icon = QIcon(str(normal_icon))
        self.hover_icon = QIcon(str(hover_icon))
        self.setIcon(self.normal_icon)

    def enterEvent(self, event):
        self.setIcon(self.hover_icon)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.setIcon(self.normal_icon)
        super().leaveEvent(event)


class BladeDetailsDialog(QDialog):

    def __init__(
        self,
        blade,
        translations,
        data_manager,
        parent
    ):
        super().__init__(parent)

        self.blade = blade
        self.tr = translations
        self.data_manager = data_manager

        self.parent_widget = parent

        self.setWindowTitle(self.tr("bladeDetails.windowTitle"))
        self.resize(500, 400)

        self.init_ui()

    def init_ui(self):

        main_layout = QVBoxLayout()

        # - header sub-layout -
        header_layout = QHBoxLayout()

        # Title
        title = QLabel(self.blade.full_name)
        title.setObjectName("title")

        edit_button = HoverIconButton(
            Path("assets/buttons/edit.png"),
            Path("assets/buttons/edit_hover.png"),
        )
        edit_button.setObjectName("editButton")

        edit_button.clicked.connect(
            self.edit_blade
        )

        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(edit_button)

        # separator
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        # -
        manufacturer_label = QLabel(
            self.tr("editBlade.field.manufacturer")
        )
        self.manufacturer_data = QLineEdit()
        self.manufacturer_data.setEnabled(False)
        self.manufacturer_data.setText(self.blade.manufacturer)

        name_label = QLabel(
            self.tr("editBlade.field.name")
        )
        self.name_data = QLineEdit()
        self.name_data.setEnabled(False)
        self.name_data.setText(self.blade.name)

        gripshape_label = QLabel(
            self.tr("bladeDetails.gripshape.label")
        )
        self.gripshape_data = QLineEdit()
        self.gripshape_data.setEnabled(False)
        self.gripshape_data.setText(
            self.tr(f"bladeTab.gripshapeSelection.{self.blade.gripshape}")
        )

        # state
        state_label = QLabel(self.tr("bladeDetails.state.label"))

        self.state_data = QLineEdit()
        self.state_data.setEnabled(False)
        if self.data_manager.blade_in_use(self.blade.id) != None:
            self.state_data.setText(
                f"{self.tr("bladeDetails.state.mountedIn")} {self.data_manager.blade_in_use(self.blade.id)}"
            )
        else:
            self.state_data.setText(
                f"{self.tr("bladeDetails.state.notInUse")}"
            )

        playtime_label = QLabel(
            self.tr("bladeDetails.playtime.label")
        )
        self.playtime_data = QLineEdit()
        self.playtime_data.setEnabled(False)
        self.playtime_data.setText(
            f"{self.data_manager.get_playtime_hours(self.blade)} "
            f"{self.tr('bladeDetails.playtime.data.hours')}"
        )

        notes_label = QLabel(
            self.tr("editBlade.field.notes")
        )
        self.notes = QTextEdit()
        self.notes.setDisabled(True)
        self.notes.setText(self.blade.notes)
        self.notes.setMinimumHeight(100)
        self.notes.setMaximumHeight(150)

        self.close_button = QPushButton(
            self.tr("bladeDetails.button.close")
        )
        self.close_button.clicked.connect(self.close)

        main_layout.addLayout(header_layout)

        main_layout.addWidget(line)

        main_layout.addWidget(manufacturer_label)
    
        main_layout.addWidget(self.manufacturer_data)

        main_layout.addWidget(name_label)
        main_layout.addWidget(self.name_data)

        main_layout.addWidget(gripshape_label)
        main_layout.addWidget(self.gripshape_data)

        main_layout.addWidget(state_label)
        main_layout.addWidget(self.state_data)

        main_layout.addWidget(playtime_label)
        main_layout.addWidget(self.playtime_data)

        main_layout.addWidget(notes_label)
        main_layout.addWidget(self.notes)

        main_layout.addWidget(self.close_button)

        self.setLayout(main_layout)


    def edit_blade(self):

        self.close()

        self.parent_widget.edit_blade()
