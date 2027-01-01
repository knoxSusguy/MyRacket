from pathlib import Path

from PySide6.QtGui import QIcon, Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from ui.dashboard_page import DashboardPage
from ui.material_page import MaterialPage
from ui.rackets_page import RacketsPage
from ui.settings_page import SettingsPage
from ui.statistics_page import StatisticsPage


class MainWindow(QMainWindow):
    def __init__(
        self,
        data_manager,
        settings_manager,
        backup_manager,
        app_signals,
        translations
        ):
        super().__init__()

        #  core funcs
        self.data_manager = data_manager
        self.settings_manager = settings_manager
        self.backup_manager = backup_manager
        self.app_signals = app_signals
        self.tr = translations

        self.setWindowTitle(self.tr("app.title"))
        self.setWindowIcon(QIcon("assets/icons/myracket.ico"))
        self.resize(975, 710)
        self.setFixedSize(
            self.size()
        )

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout()

        # Sidebar

        self.sidebar = QWidget()

        self.sidebar.setObjectName("Sidebar")


        sidebar = QVBoxLayout(self.sidebar)

        btn_dashboard = QPushButton(self.tr("nav.dashboard"))
        btn_dashboard.setFixedSize(130, 45)
        btn_dashboard.setObjectName("sidebar_btn")

        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFixedHeight(2)
        line.setStyleSheet("""
            background-color: #333333;
            border: none;
        """)

        btn_rackets = QPushButton(self.tr("nav.rackets"))
        btn_rackets.setFixedSize(130, 45)
        btn_rackets.setObjectName("sidebar_btn")

        btn_material = QPushButton(self.tr("nav.material"))
        btn_material.setFixedSize(130, 45)
        btn_material.setObjectName("sidebar_btn")

        line_2 = QFrame()
        line_2.setFrameShape(QFrame.Shape.HLine)
        line_2.setFixedHeight(2)
        line_2.setStyleSheet("""
            background-color: #333333;
            border: none;
        """)

        btn_stats = QPushButton(self.tr("nav.statistics"))
        btn_stats.setFixedSize(130, 45)
        btn_stats.setObjectName("sidebar_btn")
        btn_stats.setToolTip(
            self.tr("nav.statistics.toolTip")
        )

        btn_wiki = QPushButton(self.tr("nav.wiki"))
        btn_wiki.setFixedSize(130, 45)
        btn_wiki.setObjectName("sidebar_btn")
        btn_wiki.setEnabled(False)
        btn_wiki.setToolTip(
            self.tr("nav.wiki.toolTip")
        )

        btn_settings = QPushButton(self.tr("nav.settings"))
        btn_settings.setFixedSize(130, 45)
        btn_settings.setObjectName("sidebar_btn")

        line_3 = QFrame()
        line_3.setFrameShape(QFrame.Shape.HLine)
        line_3.setFixedHeight(2)
        line_3.setStyleSheet("""
            background-color: #333333;
            border: none;
        """)

        label_version = QLabel(f"{self.tr("version")}: {self.settings_manager.get_app_version()}")
        label_version.setObjectName("VersionLabel")
        label_version.setAlignment(Qt.AlignmentFlag.AlignCenter)

        sidebar.addWidget(btn_dashboard)
        sidebar.addWidget(line)
        sidebar.addWidget(btn_rackets)
        sidebar.addWidget(btn_material)
        sidebar.addWidget(line_2)
        sidebar.addWidget(btn_stats)
        sidebar.addWidget(btn_wiki)
        sidebar.addStretch()
        sidebar.addWidget(btn_settings)
        sidebar.addSpacing(2)
        sidebar.addWidget(line_3)
        sidebar.addSpacing(2)
        sidebar.addWidget(label_version)

        # Seiten
        self.stack = QStackedWidget()

        self.dashboard_page = DashboardPage(self.data_manager, self.settings_manager, self.app_signals, self.tr)

        self.rackets_page = RacketsPage(self.data_manager, self.settings_manager, self.app_signals, self.tr)

        self.material_page = MaterialPage(self.data_manager, self.app_signals, self.tr)

        self.statistics_page = StatisticsPage(self.data_manager, self.settings_manager, self.app_signals, self.tr)

        self.settings_page = SettingsPage(
            self.settings_manager,
            self.data_manager,
            self.backup_manager,
            self.app_signals,
            self.tr
        )


        self.stack.addWidget(self.dashboard_page)
        self.stack.addWidget(self.rackets_page)
        self.stack.addWidget(self.material_page)
        self.stack.addWidget(self.statistics_page)
        self.stack.addWidget(self.settings_page)

        # Navigation
        btn_dashboard.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.dashboard_page)
        )

        btn_rackets.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.rackets_page)
        )

        btn_material.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.material_page)
        )

        btn_stats.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.statistics_page)
        )

        btn_settings.clicked.connect(
            lambda: self.stack.setCurrentWidget(self.settings_page)
        )

        # Signal switches
        self.app_signals.switch_to_rackets_page.connect(
            lambda: self.stack.setCurrentWidget(self.rackets_page)
        )

        self.app_signals.switch_to_material_page.connect(
            lambda: self.stack.setCurrentWidget(self.material_page)
        )

        self.app_signals.switch_to_material_tab.connect(
            self.switch_to_material_tab
        )

        # layout
        main_layout.addWidget(self.sidebar)
        #main_layout.addLayout(sidebar, 1)
        main_layout.addWidget(self.stack, 4)

        central_widget.setLayout(main_layout)

        self.apply_styles()


    def update_rackets(self):
        self.rackets_page.refresh_rackets()

    def switch_to_material_tab(self, tab):
        self.stack.setCurrentWidget(self.material_page)

        if tab == "blades":
            self.material_page.show_blade_tab()
        else:
            self.material_page.show_rubber_tab()

    def apply_styles(self):
        style_path = Path(__file__).resolve().parent / "style.qss"
        if style_path.exists():
            self.setStyleSheet(style_path.read_text(encoding="utf-8"))