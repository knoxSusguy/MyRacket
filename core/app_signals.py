from PySide6.QtCore import QObject, Signal


class AppSignals(QObject):

    # Dashboard

    switch_to_rackets_page = Signal()

    switch_to_material_page = Signal()

    switch_to_material_tab = Signal(str)

    # Material

    rubber_updated = Signal()

    blade_updated = Signal()

    # Schläger

    racket_updated = Signal()

    active_racket_updated = Signal()

    # Einstellungen

    username_changed = Signal()

    # Komplett-Refresh

    refresh_all = Signal()