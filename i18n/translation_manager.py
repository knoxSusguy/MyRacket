import json
from pathlib import Path


class TranslationManager:

    def __init__(self, language="de"):

        self.language = language

        self.translations = {}

        self.load_language()

    def __call__(self, key):
        return self.get(key)

    def load_language(self):

        path = Path(
            f"i18n/{self.language}.json"
        )

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as file:

            self.translations = json.load(
                file
            )

    def get(self, key):

        return self.translations.get(
            key,
            key
        )

    def tr(self, key):

        return self.get(key)