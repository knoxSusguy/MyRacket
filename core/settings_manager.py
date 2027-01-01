import json
from pathlib import Path


class SettingsManager:

    def __init__(self, app_signals):

        self.file_path = Path(
            "data/settings.json"
        )

        self.app_signals = app_signals

        self.app_version = "0.7.6"
        self.settings_format = "V1.1"

        self.ensure_file()
        self.init_settings()

    def ensure_file(self):

        if not self.file_path.exists():

            default_settings = {
                "username": ""
            }

            with open(
                self.file_path,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    default_settings,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

    def load(self):

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def save(self, settings):

        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                settings,
                file,
                indent=4,
                ensure_ascii=False
            )

    # settings initialisation
    def init_settings(self):

        self.set_app_version_to_current()

        if self.ensure_settings_version() != True:
            self.reset_settings()
            print("Damaged settings file detected. Settings reset.")

    # -- Import Settings from JSON --
    
    def import_settings(self, backup_settings):

        settings = self.load()

        # app version (set to current)
        self.set_app_version_to_current()

        # first startup
        settings["first_startup"] = backup_settings["first_startup"]

        # language
        settings["language"] = backup_settings["language"]

        # username
        settings["username"] = backup_settings["username"]

        # active racket
        settings["active_racket_id"] = backup_settings["active_racket_id"]

        # apply
        self.save(settings)


    # App Version

    def get_app_version(self):

        settings = self.load()

        return settings.get(
            "app_version",
            ""
        )

    def set_app_version_to_current(self):

        settings = self.load()

        settings["app_version"] = self.app_version

        self.save(settings)


    # Username

    def get_username(self):

        settings = self.load()

        if settings.get("username", "") == "":
            return None
        
        else:
            return settings.get("username","")

    def set_username(self, username):

        settings = self.load()

        settings["username"] = username

        self.save(settings)


    # First Startup check

    def check_first_startup(self):

        settings = self.load()

        return settings.get(
            "first_startup",
            ""
        )


    def set_first_startup(self, value):

        settings = self.load()

        settings["first_startup"] = value

        self.save(settings)

    # Language

    def get_language(self):

        settings = self.load()

        return settings.get("language","") or "en"

    def set_language(self, language):

        settings = self.load()

        settings["language"] = language

        print("Set language to:", language)

        self.save(settings)


    # Active racket

    def get_active_racket(self):

        settings = self.load()

        return settings.get("active_racket_id", 0)

    def set_active_racket(self, racket_id):

        settings = self.load()

        settings["active_racket_id"] = racket_id

        print("Set active racket id to", racket_id)

        self.save(settings)


    # Program Reset

    def reset_settings(self):

        settings = self.load()

        settings["app_version"] = self.app_version
        settings["settings_format"] = self.settings_format

        settings["first_startup"] = True
        settings["language"] = "en"
        settings["username"] = None
        settings["active_racket_id"] = 0

        self.save(settings)


    def ensure_settings_version(self):

        settings = self.load()

        return settings["settings_format"] == self.settings_format