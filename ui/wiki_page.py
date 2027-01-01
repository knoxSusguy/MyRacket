from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout, QWidget


class WikiPage(QWidget):
    def __init__(self, translations):
        super().__init__()

        self.tr = translations

        main_layout = QVBoxLayout()

        # Header

        header_layout = QHBoxLayout()

        title = QLabel(self.tr("wiki.title"))
        title.setObjectName("title")

        header_layout.addWidget(title)
        header_layout.addStretch()

        main_layout.addLayout(
            header_layout
        )

        # Trennlinie

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)

        main_layout.addWidget(line)
        main_layout.addStretch()

        # ----
        self.setLayout(main_layout)