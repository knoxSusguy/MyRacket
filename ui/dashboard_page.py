from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)

from ui.elements.active_racket_display import ActiveRacketDisplay
from ui.elements.active_racket_playtime_info import ActiveRacketPlaytimeInfo
from ui.elements.material_info import MaterialInfo


class DashboardPage(QWidget):
    def __init__(
        self,
        data_manager,
        settings_manager,
        app_signals,
        translations
        ):
        super().__init__()

        # core
        self.data_manager = data_manager
        self.settings_manager = settings_manager
        self.app_signals = app_signals
        self.tr = translations

        # signals connect

        # active racket updated
        self.app_signals.active_racket_updated.connect(
            self.refresh_active_racket_display
        )
        self.app_signals.active_racket_updated.connect(
            self.refresh_material_info
        )
        self.app_signals.active_racket_updated.connect(
            self.refresh_active_racket_playtime_info
        )

        # racket updated
        self.app_signals.racket_updated.connect(
            self.refresh_active_racket_display
        )
        self.app_signals.racket_updated.connect(
            self.refresh_material_info
        )
        self.app_signals.racket_updated.connect(
            self.refresh_active_racket_playtime_info
        )

        # blade updated
        self.app_signals.blade_updated.connect(
            self.refresh_active_racket_display
        )

        self.app_signals.blade_updated.connect(
            self.refresh_material_info
        )
        self.app_signals.blade_updated.connect(
            self.refresh_active_racket_playtime_info
        )

        # rubber updated
        self.app_signals.rubber_updated.connect(
            self.refresh_active_racket_display
        )

        self.app_signals.rubber_updated.connect(
            self.refresh_material_info
        )
        self.app_signals.rubber_updated.connect(
            self.refresh_active_racket_playtime_info
        )

        # refresh all
        self.app_signals.refresh_all.connect(
            self.refresh_active_racket_display
        )

        self.app_signals.refresh_all.connect(
            self.refresh_material_info
        )
        self.app_signals.refresh_all.connect(
            self.refresh_active_racket_playtime_info
        )


        self.init_ui()


    def init_ui(self):

        main_layout = QVBoxLayout()

        # Header
        header_layout = QHBoxLayout()

        title = QLabel(self.tr("dashboard.title"))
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

        # Geeting
        greeting_text = f"{self.tr('dashboard.greeting')}!"

        if self.settings_manager.get_username() is not None:
            greeting_text = f"{self.tr("dashboard.greeting")}, {self.settings_manager.get_username()}!"
        self.greeting = QLabel(greeting_text)
        self.greeting.setObjectName("greeting")

        self.app_signals.username_changed.connect(self.change_greeting)


        # -- data widget --

        # - outer widget -
        self.data_widget = QWidget()
        self.data_widget.setObjectName("dataWidget")

        data_widget = QHBoxLayout(self.data_widget) # # outer widget layout


        # - active racket sub-layout -
        self.active_racket_layout = QVBoxLayout() # vertical layout for title above card

        # Set the active racket title label based on whether an active racket is selected
        if self.settings_manager.get_active_racket() != 0:
            self.active_racket_title = QLabel(self.tr("dashboard.activeRacketTitle"))
        else:
            self.active_racket_title = QLabel(self.tr("dashboard.noActiveRacket"))
        self.active_racket_title.setObjectName("subTitle")
        self.active_racket_title.setFixedWidth(240)
        self.active_racket_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.active_racket_layout.addWidget(self.active_racket_title) # add title label to sub-layout layout

        # create card and add to sub-layout
        self.refresh_active_racket_display()

        # add sub-layout to outer widget layout
        data_widget.addLayout(self.active_racket_layout)

        # - separator -
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.VLine)
        separator.setObjectName("dataWidgetSeparator")
        separator.setFixedWidth(2)

        # add separator to outer widget layout
        data_widget.addSpacing(5)
        data_widget.addWidget(separator)
        data_widget.addSpacing(5)


        # - active racket playtime sub-layout -
        self.active_racket_playtime_info_layout = QVBoxLayout() # vertical layout for title above card

        # active racket playtime info title label
        if self.settings_manager.get_active_racket() != 0:
            self.active_racket_playtime_info_title = QLabel(self.tr("dashboard.ActiveRacketPlaytimeInfo.title"))
        else:
            self.active_racket_playtime_info_title = QLabel(self.tr("dashboard.ActiveRacketPlaytimeInfo.title.noActiveRacket"))
        self.active_racket_playtime_info_title.setObjectName("subTitle")
        self.active_racket_playtime_info_title.setFixedWidth(240)
        self.active_racket_playtime_info_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.active_racket_playtime_info_layout.addWidget(self.active_racket_playtime_info_title) # add title label to sub-layout layout

        # create card and add to sub-layout
        self.refresh_active_racket_playtime_info()

        # add sub-layout to outer widget layout
        data_widget.addLayout(self.active_racket_playtime_info_layout)


        # - separator -
        separator_2 = QFrame()
        separator_2.setFrameShape(QFrame.Shape.VLine)
        separator_2.setObjectName("dataWidgetSeparator")
        separator_2.setFixedWidth(2)

        # add separator to outer widget layout
        data_widget.addSpacing(5)
        data_widget.addWidget(separator_2)
        data_widget.addSpacing(5)


        # - material info sub-layout -
        self.material_info_layout = QVBoxLayout() # vertical layout for title above card

        # material info title label
        self.material_info_title = QLabel(self.tr("dashboard.materialInfo.title"))
        self.material_info_title.setObjectName("subTitle")
        self.material_info_title.setFixedWidth(240)
        self.material_info_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.material_info_layout.addWidget(self.material_info_title) # add title label to sub-layout layout

        # create card and add to sub-layout
        self.refresh_material_info()

        # add sub-layout to outer widget layout
        data_widget.addLayout(self.material_info_layout)


        # stretch
        data_widget.addStretch()

        # Layout
        main_layout.addWidget(self.greeting)

        main_layout.addSpacing(12)

        main_layout.addWidget(self.data_widget) # add outer widget with its layout to main layout

        main_layout.addStretch()

        self.setLayout(main_layout)


    def change_greeting(self):

        greeting_text = f'{self.tr("dashboard.greeting")}, {self.settings_manager.get_username()}!'
        self.greeting.setText(greeting_text)


    def refresh_active_racket_display(self):

        old_card = getattr(self, "active_racket_card", None)
        layout = self.active_racket_layout.layout() if hasattr(self, "data_widget") else None
        card_index = layout.indexOf(old_card) if layout and old_card else -1

        if self.has_active_racket():
            self.active_racket = self.data_manager.get_racket_by_id(self.settings_manager.get_active_racket())
        else:
            self.active_racket = None

        if self.active_racket is not None:
            title_text = self.tr("dashboard.activeRacketTitle")
        else:
            title_text = self.tr("dashboard.noActiveRacket")
        self.active_racket_title.setText(title_text)

        if self.active_racket is not None:
            self.active_racket_card = ActiveRacketDisplay(
                    self.active_racket,
                    self.data_manager,
                    self.settings_manager,
                    self.tr,
                    self.app_signals
                )

        if isinstance(layout, QVBoxLayout):
            if isinstance(old_card, QWidget) and card_index >= 0:
                layout.removeWidget(old_card)
                old_card.deleteLater()
            elif self.active_racket is not None:
                card_index = layout.indexOf(self.active_racket_title) + 1

            if self.active_racket is not None and card_index >= 0:
                layout.insertWidget(card_index, self.active_racket_card)
            elif self.active_racket is None and hasattr(self, "active_racket_card"):
                del self.active_racket_card


    def refresh_material_info(self):
        old_card = getattr(self, "material_info_card", None)
        card_index = self.material_info_layout.indexOf(old_card) if old_card else -1

        self.material_info_card = MaterialInfo(
            self.data_manager,
            self.settings_manager,
            self.tr,
            self.app_signals
        )

        if isinstance(old_card, QWidget) and card_index >= 0:
            self.material_info_layout.removeWidget(old_card)
            old_card.deleteLater()
        else:
            card_index = self.material_info_layout.indexOf(self.material_info_title) + 1

        self.material_info_layout.insertWidget(
            card_index,
            self.material_info_card
        )

    def has_active_racket(self):
        return self.settings_manager.get_active_racket() != 0


    def refresh_active_racket_playtime_info(self):
        layout = self.active_racket_playtime_info_layout
        old_card = getattr(self, "active_racket_playtime_info_card", None)
        if isinstance(old_card, QWidget):
            layout.removeWidget(old_card)
            old_card.deleteLater()
        self.active_racket_playtime_info_card = None

        active_racket_id = self.settings_manager.get_active_racket()
        racket = (
            self.data_manager.get_racket_by_id(active_racket_id)
            if active_racket_id
            else None
        )
        if racket is None:
            return

        if racket is not None:
            title_text = self.tr("dashboard.ActiveRacketPlaytimeInfo.title")
        else:
            title_text = self.tr("dashboard.ActiveRacketPlaytimeInfo.title.noActiveRacket")
        self.active_racket_playtime_info_title.setText(title_text)

        card = ActiveRacketPlaytimeInfo(
            racket,
            self.data_manager,
            self.settings_manager,
            self.tr,
            self.app_signals
        )
        self.active_racket_playtime_info_card = card
        card_index = layout.indexOf(
            self.active_racket_playtime_info_title
        ) + 1
        layout.insertWidget(card_index, card)