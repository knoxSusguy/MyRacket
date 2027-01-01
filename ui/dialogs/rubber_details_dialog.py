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


class RubberDetailsDialog(QDialog):

    def __init__(
        self,
        rubber,
        translations,
        data_manager,
        parent
    ):
        super().__init__(parent)

        self.rubber = rubber
        self.tr = translations
        self.data_manager = data_manager

        self.parent_widget = parent

        self.setWindowTitle(self.tr("rubberDetails.windowTitle"))
        self.resize(500, 400)

        self.init_ui()

    def init_ui(self):

        main_layout = QVBoxLayout()

        # - header sub-layout -
        header_layout = QHBoxLayout()

        # Title
        title = QLabel(self.rubber.full_name)
        title.setObjectName("title")

        edit_button = HoverIconButton(
            Path("assets/buttons/edit.png"),
            Path("assets/buttons/edit_hover.png"),
        )
        edit_button.setObjectName("editButton")

        edit_button.clicked.connect(
            self.edit_rubber
        )

        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(edit_button)

        # - Separator -
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        # manufacturer
        manufacturer_label = QLabel(
            self.tr("editRubber.field.manufacturer")
        )

        self.manufacturer_data = QLineEdit()
        self.manufacturer_data.setEnabled(False)
        self.manufacturer_data.setText(
            self.rubber.manufacturer
        )

        # Name
        name_label = QLabel(
            self.tr("editRubber.field.name")
        )

        self.name_data = QLineEdit()
        self.name_data.setEnabled(False)
        self.name_data.setText(
            self.rubber.name
        )

        # sponge thickness
        sponge_thickness_label = QLabel(self.tr("rubberDetails.spongeThickness.label"))

        self.sponge_thickness_data = QLineEdit()
        self.sponge_thickness_data.setEnabled(False)
        self.sponge_thickness_data.setText(
            f"{self.rubber.sponge_thickness} mm"
        )

        # color
        color_label = QLabel(self.tr("rubberDetails.color.label"))

        self.color_data = QLineEdit()
        self.color_data.setEnabled(False)
        self.color_data.setText(
            self.tr(f"rubberTab.colorSelection.{self.rubber.color}")
        )

        # state
        state_label = QLabel(self.tr("rubberDetails.state.label"))

        self.state_data = QLineEdit()
        self.state_data.setEnabled(False)
        if self.data_manager.rubber_in_use(self.rubber.id) != None:
            self.state_data.setText(
                f"{self.tr("rubberDetails.state.mountedIn")} {self.data_manager.rubber_in_use(self.rubber.id)}"
            )
        else:
            self.state_data.setText(
                f"{self.tr("rubberDetails.state.notInUse")}"
            )

        # playtime
        playtime_label = QLabel(self.tr("rubberDetails.playtime.label"))

        self.playtime_data = QLineEdit()
        self.playtime_data.setEnabled(False)
        self.playtime_data.setText(
            f"{self.data_manager.get_playtime_hours(self.rubber)} {self.tr("rubberDetails.playtime.data.hours")}"
        )

        # Notes
        notes_label = QLabel(
            self.tr("editRubber.field.notes")
        )

        self.notes = QTextEdit()
        self.notes.setDisabled(True)
        self.notes.setText(
            self.rubber.notes
        )
        self.notes.setMinimumHeight(100)
        self.notes.setMaximumHeight(150)

        # Speichern Button
        self.close_button = QPushButton(self.tr("rubberDetails.button.close"))
        self.close_button.clicked.connect(
            self.close
        )


        # Layout
        main_layout.addLayout(header_layout)

        main_layout.addWidget(line)

        main_layout.addWidget(manufacturer_label)
        main_layout.addWidget(self.manufacturer_data)

        main_layout.addWidget(name_label)
        main_layout.addWidget(self.name_data)

        main_layout.addWidget(sponge_thickness_label)
        main_layout.addWidget(self.sponge_thickness_data)

        main_layout.addWidget(color_label)
        main_layout.addWidget(self.color_data)

        main_layout.addWidget(state_label)
        main_layout.addWidget(self.state_data)

        main_layout.addWidget(playtime_label)
        main_layout.addWidget(self.playtime_data)

        main_layout.addWidget(notes_label)
        main_layout.addWidget(self.notes)

        main_layout.addWidget(self.close_button)

        self.setLayout(main_layout)


    def edit_rubber(self):

        self.close()

        self.parent_widget.edit_rubber()
