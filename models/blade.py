from dataclasses import dataclass


@dataclass
class Blade:
    id: int

    manufacturer: str
    name: str

    gripshape: str

    playtime: int = 0 # in minutes

    notes: str = ""

    @property
    def full_name(self) -> str:
        return f"{self.manufacturer} {self.name}"

    @property
    def full_designation(self) -> str:
        return f"{self.manufacturer} {self.name} ({self.gripshape})"
