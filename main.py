import atexit
import sys

from PySide6.QtWidgets import QApplication

from core.app_signals import AppSignals
from core.backup_manager import BackupManager
from core.data_manager import DataManager
from core.log_handler import lm_d
from core.settings_manager import SettingsManager
from i18n.translation_manager import TranslationManager
from ui.main_window import MainWindow

# Init Managers
app_signals = AppSignals()
lm_d("Signals initialised")

data_manager = DataManager()
lm_d("Data manager initialised")

settings_manager = SettingsManager(app_signals)
lm_d("Settings manager initialised")

# Init language
translations = TranslationManager(settings_manager.get_language())
lm_d("Translation manager initialised")

backup_manager = BackupManager(
    data_manager,
    settings_manager,
    translations
)
lm_d("Backup manager initialised")

# -- Main Loop --
if __name__ == "__main__":
    app = QApplication(sys.argv)
    lm_d("Created QApplication")

    window = MainWindow(
        data_manager,
        settings_manager,
        backup_manager,
        app_signals,
        translations
        )
    window.show()
    lm_d("Rendered window")

    lm_d("Checking if first startup ...")
    if settings_manager.check_first_startup() != False:
        settings_manager.set_first_startup(False)
        lm_d("\tFirst startup detected, set parameter to False")
    else:
        lm_d("\tNo first startup detected")


    atexit.register(lambda: lm_d("Application exited\n\n"))
    sys.exit(app.exec())