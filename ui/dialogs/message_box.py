from PySide6.QtWidgets import QMessageBox

MESSAGE_BOX_STYLE = """
QMessageBox {
    background-color: #252526;
    color: white;
}

QLabel {
    background-color: transparent;
    color: white;
}

QPushButton {
    background-color: #2d2d2d;
    border: none;
    border-radius: 8px;
    padding: 8px 16px;
    color: white;
}

QPushButton:hover {
    background-color: #404040;
}
"""


def _create_message_box(
    parent,
    translations,
    icon,
    title,
    text,
    buttons
):
    message_box = QMessageBox(parent)
    message_box.setIcon(icon)
    message_box.setWindowTitle(title)
    message_box.setText(text)
    message_box.setStandardButtons(buttons)
    message_box.setStyleSheet(MESSAGE_BOX_STYLE)

    button_labels = {
        QMessageBox.StandardButton.Ok: "messageBox.button.ok",
        QMessageBox.StandardButton.Yes: "messageBox.button.yes",
        QMessageBox.StandardButton.No: "messageBox.button.no",
    }

    for button, key in button_labels.items():
        if buttons & button:
            message_box.button(button).setText(translations(key))

    return message_box


def show_warning(parent, translations, title, text):
    message_box = _create_message_box(
        parent,
        translations,
        QMessageBox.Icon.Warning,
        title,
        text,
        QMessageBox.StandardButton.Ok
    )
    message_box.exec()


def ask_question(parent, translations, title, text):
    message_box = _create_message_box(
        parent,
        translations,
        QMessageBox.Icon.Question,
        title,
        text,
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
    )
    return QMessageBox.StandardButton(message_box.exec())


def create_information_box(parent, translations, title, text):
    message_box = _create_message_box(
        parent,
        translations,
        QMessageBox.Icon.Information,
        title,
        text,
        QMessageBox.StandardButton.Ok
    )
    return message_box
