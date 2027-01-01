from PySide6.QtCore import Qt
from PySide6.QtGui import QFontMetrics
from PySide6.QtWidgets import QFrame, QLabel, QMenu, QVBoxLayout

from ui.elements.racket_visual import RacketVisual


class RacketCard(QFrame):

    def __init__(
        self,
        racket,
        parent_page,
        data_manager,
        settings_manager,
        translations,
        parent=None
    ):
        super().__init__(parent)

        self.racket = racket
        self.parent_page = parent_page
        self.data_manager = data_manager
        self.settings_manager = settings_manager
        self.tr = translations

        if self.settings_manager.get_active_racket() == self.racket.id:
            self.is_active = True
            self.setObjectName(
                "racketCardActive"
            )
        else:
            self.is_active = False
            self.setObjectName(
                "racketCard"
            )

        self.setFixedSize(240, 240)

        if self.is_active:
            self.doubleClick_action = lambda: self.parent_page.set_inactive_racket(self.racket)
        else:
            self.doubleClick_action = lambda: self.parent_page.set_active_racket(self.racket)

        self.setContextMenuPolicy(
            Qt.ContextMenuPolicy.CustomContextMenu
        )

        self.customContextMenuRequested.connect(
            self.show_context_menu
        )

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


    def show_context_menu(
        self,
        position
    ):

        menu = QMenu(self)
        menu.setObjectName("racketMenu")

        edit_action = menu.addAction(
            self.tr("racketCard.contextMenu.edit")
        )

        delete_action = menu.addAction(
            self.tr("racketCard.contextMenu.delete")
        )

        menu.addSeparator()

        if self.is_active == True:
            set_active_action = menu.addAction(
                self.tr("racketCard.contextMenu.setInactive")
            )
        else:
            set_active_action = menu.addAction(
                self.tr("racketCard.contextMenu.setActive")
            )

        add_playtime_action = menu.addAction(
            self.tr("racketCard.contextMenu.addPlaytime")
        )

        action = menu.exec(
            self.mapToGlobal(position)
        )

        if action == edit_action:

            self.parent_page.edit_racket(
                self.racket
            )

        elif action == delete_action:

            self.parent_page.delete_racket(
                self.racket
            )

        elif action == set_active_action:

            if self.is_active == True:
                self.parent_page.set_inactive_racket()   
            else:
                self.parent_page.set_active_racket(
                    self.racket
                )       

        elif action == add_playtime_action:

            self.parent_page.open_add_playtime_dialog(
                self.racket
            )

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.doubleClick_action()
            event.accept()
            return

        super().mouseDoubleClickEvent(event)