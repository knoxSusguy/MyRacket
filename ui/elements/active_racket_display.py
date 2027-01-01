from PySide6.QtCore import Qt
from PySide6.QtGui import QFontMetrics
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout

from ui.elements.racket_visual import RacketVisual


class ActiveRacketDisplay(QFrame):

    def __init__(
        self,
        racket,
        data_manager,
        settings_manager,
        translations,
        app_signals,
        parent=None
    ):
        super().__init__(parent)

        self.racket = racket
        self.data_manager = data_manager
        self.settings_manager = settings_manager
        self.tr = translations
        self.app_signals = app_signals

        self.setObjectName(
            "racketCard"
        )

        self.setFixedSize(240, 240)

        # racket parts
        self.blade = self.data_manager.get_blade_by_id(
            racket.blade_id
        )

        self.fh = self.data_manager.get_rubber_by_id(
            racket.forehand_rubber_id
        )

        self.bh = self.data_manager.get_rubber_by_id(
            racket.backhand_rubber_id
        )

        # Color visual
        self.visual = RacketVisual(
            self.fh.color,
            self.bh.color
        )

        self.init_ui()


    def init_ui(self):

        layout = QVBoxLayout()

        # Title
        title = QLabel(
            self.racket.name
        )
        title.setObjectName("cardTitle")

        # Blade Name
        blade_label = QLabel()

        full_text = self.blade.full_name
        metrics = QFontMetrics(blade_label.font())
        short_text = metrics.elidedText(
            full_text,
            Qt.TextElideMode.ElideRight,
            167  # maximale Breite in px
        )
        blade_label.setText(short_text)
        blade_label.setToolTip(full_text)

        blade_label.setObjectName("cardLine")


        # Line
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)


        # Forehand rubber name
        fh_label_text = f"{self.tr("racketCard.fh")}: {self.fh.full_name}"

        fh_label = QLabel()

        full_text = fh_label_text
        metrics = QFontMetrics(fh_label.font())
        short_text = metrics.elidedText(
            full_text,
            Qt.TextElideMode.ElideRight,
            167  # maximale Breite in px
        )
        fh_label.setText(short_text)
        fh_label.setToolTip(full_text)

        fh_label.setObjectName("cardLine")


        # Backhand rubber name
        bh_label_text = f"{self.tr("racketCard.bh")}: {self.bh.full_name}"

        bh_label = QLabel()

        full_text = bh_label_text
        metrics = QFontMetrics(bh_label.font())
        short_text = metrics.elidedText(
            full_text,
            Qt.TextElideMode.ElideRight,
            167  # maximale Breite in px
        )
        bh_label.setText(short_text)
        bh_label.setToolTip(full_text)
        
        bh_label.setObjectName("cardLine")


        # Add to layout
        layout.addWidget(title)

        layout.addWidget(
            self.visual,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        layout.addSpacing(15)

        layout.addWidget(blade_label)
        layout.addWidget(line)
        layout.addWidget(fh_label)
        layout.addWidget(bh_label)

        layout.addStretch()

        layout.setContentsMargins(
            15, 15, 15, 15
        )
    
        # Set layout
        self.setLayout(layout)


    def mouseDoubleClickEvent(self, event):

        if event.button() == Qt.MouseButton.LeftButton:

            self.app_signals.switch_to_rackets_page.emit()

        super().mouseDoubleClickEvent(
            event
        )