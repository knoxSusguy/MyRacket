import json
from dataclasses import asdict
from pathlib import Path

from models.blade import Blade
from models.racket import Racket
from models.rubber import Rubber


class DataManager:

    def __init__(self):
        self.file_path = Path("data/material.json")

        self.data_format = "V1.1"

    def load(self):
        with open(self.file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def save(self, data):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data,
                      file,
                      indent=4,
                      ensure_ascii=False
                    )

    # -- Reset Data --
    def reset_data(self):

        data = self.load()

        data["data_format"] = self.data_format

        data["rubbers"] = []
        data["blades"] = []
        data["rackets"] = []

        self.save(data)


    # -- Import Data from JSON --
    
    def import_data(self, backup_data):

        data = self.load()

        data["rubbers"] = backup_data["rubbers"]
        data["blades"] = backup_data["blades"]
        data["rackets"] = backup_data["rackets"]

        self.save(data)


    # -- Rubber Management --
    def add_rubber(self, rubber: Rubber):

        data = self.load()

        data["rubbers"].append(
            asdict(rubber)
        )

        self.save(data)

    def get_rubbers(self):

        data = self.load()

        return [
            Rubber(**rubber_data)
            for rubber_data in data["rubbers"]
        ]

    def get_rubber_by_id(self, rubber_id):

        for rubber in self.get_rubbers():

            if rubber.id == rubber_id:
                return rubber

        return None

    # Bearbeiten und Löschen
    def update_rubber(self, updated_rubber):

        data = self.load()

        for index, rubber in enumerate(
            data["rubbers"]
        ):

            if rubber["id"] == updated_rubber.id:

                data["rubbers"][index] = (
                    asdict(updated_rubber)
                )

                break

        self.save(data)
    
    def delete_rubber(self, rubber_id):

        data = self.load()

        data["rubbers"] = [
            rubber
            for rubber in data["rubbers"]
            if rubber["id"] != rubber_id
        ]

        self.save(data)

    # Verwendung prüfen
    def rubber_in_use(
        self,
        rubber_id
    ):

        for racket in self.get_rackets():

            if (
                racket.forehand_rubber_id
                == rubber_id
            ):
                print(racket.id,":", racket.name)
                return racket.name

            if (
                racket.backhand_rubber_id
                == rubber_id
            ):
                print(racket.id,":", racket.name)
                return racket.name

        return None


    # -- Blade Management --
    def add_blade(self, blade: Blade):

        data = self.load()

        data["blades"].append(
            asdict(blade)
        )

        self.save(data)

    def get_blades(self):

        data = self.load()

        return [
            Blade(**blade_data)
            for blade_data in data["blades"]
        ]

    def get_blade_by_id(self, blade_id):

        for blade in self.get_blades():

            if blade.id == blade_id:
                return blade

        return None

    # Bearbeiten und Löschen
    def update_blade(self, updated_blade):

        data = self.load()

        for index, blade in enumerate(
            data["blades"]
        ):

            if blade["id"] == updated_blade.id:

                data["blades"][index] = (
                    asdict(updated_blade)
                )

                break

        self.save(data)

    def delete_blade(self, blade_id):

        data = self.load()

        data["blades"] = [
            blade
            for blade in data["blades"]
            if blade["id"] != blade_id
        ]

        self.save(data)

    # Verwendung prüfen
    def blade_in_use(
        self,
        blade_id
    ):

        for racket in self.get_rackets():

            if (
                racket.blade_id
                == blade_id
            ):
                return racket.name

        return None


    # -- Racket Management --
    def add_racket(self, racket: Racket):

        data = self.load()

        data["rackets"].append(
            asdict(racket)
        )

        self.save(data)

    def get_rackets(self):

        data = self.load()

        return [
            Racket(**racket_data)
            for racket_data in data["rackets"]
        ]

    def get_racket_by_id(self, racket_id):

        for racket in self.get_rackets():

            if racket.id == racket_id:
                return racket

        return None

    # Bearbeiten und Löschen
    def update_racket(self, updated_racket):

        data = self.load()

        for index, racket in enumerate(
            data["rackets"]
        ):

            if racket["id"] == updated_racket.id:

                data["rackets"][index] = (
                    asdict(updated_racket)
                )

                break

        self.save(data)

    def delete_racket(self, racket_id):

        data = self.load()

        data["rackets"] = [
            racket
            for racket in data["rackets"]
            if racket["id"] != racket_id
        ]

        self.save(data)



    # -- ID Management --
    def get_next_rubber_id(self):

        rubbers = self.get_rubbers()

        if not rubbers:
            return 1

        return max(rubber.id for rubber in rubbers) + 1

    def get_next_blade_id(self):

        blades = self.get_blades()

        if not blades:
            return 1

        return max(blade.id for blade in blades) + 1

    def get_next_racket_id(self):

        rackets = self.get_rackets()

        if not rackets:
            return 1

        return max(racket.id for racket in rackets) + 1


    # Get material info

    def get_rubber_count(self):
        return len(self.get_rubbers())


    def get_blades_count(self):
        return len(self.get_blades())

    def get_rackets_count(self):
        return len(self.get_rackets())


    # -- Playtime Handling --
    def add_racket_playtime(
        self,
        racket,
        minutes
    ):
        if minutes <= 0:
            return
        
        
        blade = self.get_blade_by_id(
        racket.blade_id
        )

        fh_rubber = self.get_rubber_by_id(
        racket.forehand_rubber_id
        )

        bh_rubber = self.get_rubber_by_id(
        racket.backhand_rubber_id
        )

        self.add_blade_playtime(
            blade.id, # type: ignore
            minutes
        )

        self.add_rubber_playtime(
            fh_rubber.id, # type: ignore
            minutes
        )

        self.add_rubber_playtime(
            bh_rubber.id, # type: ignore
            minutes
        )


    def add_rubber_playtime(
        self,
        rubber_id: int,
        minutes: int
    ):

        rubbers = self.get_rubbers()

        for rubber in rubbers:

            if rubber.id == rubber_id:

                rubber.playtime += minutes

                self.update_rubber(
                    rubber
                )

                return

    def add_blade_playtime(
        self,
        blade_id: int,
        minutes: int
    ):

        blades = self.get_blades()

        for blade in blades:

            if blade.id == blade_id:

                blade.playtime += minutes

                self.update_blade(
                    blade
                )

                return
            

    def get_playtime_hours(self, item):

        playtime = item.playtime

        playtime_hours = playtime / 60

        playtime_hours_rounded = round(playtime_hours, 1)

        return playtime_hours_rounded


    def get_avg_playtime(self, type):

        if type not in ["rubber", "blade"]:
            raise ValueError("Positional argument must be 'rubber' or 'blade'")

        elif type == "rubber":
            rubbers = self.get_rubbers()
            playtimes = []
            avg_playtime = 0

            for rubber in rubbers:
                playtimes.append(rubber.playtime)
                print(playtimes)

                avg_playtime = (sum(playtimes) / len(playtimes) if playtimes else 0) / 60

            return round(avg_playtime, 1)

        elif type == "blade":
            blades = self.get_blades()
            playtimes = []
            avg_playtime = 0

            for blade in blades:
                playtimes.append(blade.playtime)
                print(playtimes)

                avg_playtime = (sum(playtimes) / len(playtimes) if playtimes else 0) / 60

            return round(avg_playtime, 1)

                