from dataclasses import dataclass


@dataclass
class Racket:
    id: int

    name: str

    blade_id: int

    forehand_rubber_id: int
    backhand_rubber_id: int

    notes: str = ""