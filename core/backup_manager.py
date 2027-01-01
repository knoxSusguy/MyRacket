import csv
import json
from datetime import datetime
from pathlib import Path

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QFileDialog

from ui.dialogs.message_box import create_information_box


class BackupManager:

    def __init__(
        self,
        data_manager,
        settings_manager,
        translations
        ):

        self.data_manager = data_manager
        self.settings_manager = settings_manager
        self.tr = translations


    # Get filenames

    def get_json_filename(self):

        timestamp = datetime.now().strftime(
            "%Y-%m-%d_%H-%M"
        )

        filename = f"myracket_backup_{timestamp}.json"
        print("Backup filename:", filename)

        return filename


    def get_csv_filenames(self, folder_path):

        timestamp = datetime.now().strftime(
            "%Y-%m-%d_%H-%M"
        )

        export_folder = (
            Path(folder_path) / f"MyRacket_Material_Export_{timestamp}"
        )

        export_folder.mkdir(
            exist_ok=True
        )

        print("Export folder:", export_folder)

        file_path_rubber = (export_folder / "rubbers.csv")
        file_path_blades = (export_folder / "blades.csv")
        file_path_rackets = (export_folder / "rackets.csv")

        return (
            file_path_rubber,
            file_path_blades,
            file_path_rackets
        )


    # -- JSON --

    def export_json(self):
        
        filename = self.get_json_filename()
        print("Exporting", filename)

        file_path, _ = QFileDialog.getSaveFileName(
            None,
            self.tr("backupManager.exportJson.dialog.title"),
            filename,
            self.tr("backupManager.exportJson.dialog.filter")
        )

        if not file_path:
            return

        # Content
        material = self.data_manager.load()
        settings = self.settings_manager.load()

        backup_content = {

            "backup_time": datetime.now().strftime("%Y-%m-%d_%H-%M"),

            "data": material,

            "settings": settings
        }

        # create file with meta information
        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                backup_content,
                file,
                indent=4,
                ensure_ascii=False
            )

        # ensure success
        backup_file_path = Path(file_path)

        if backup_file_path.is_file():
            msg = create_information_box(
                None,
                self.tr,
                self.tr("backupManager.exportJson.success.title"),
                f"{self.tr('backupManager.exportJson.success.text')}\n\n{file_path}"
            )
            msg.setWindowIcon(
                QIcon(
                    "assets/icons/myracket.ico"
                )
            )
            msg.exec()

    
    def import_json(self):

        file_path, _ = QFileDialog.getOpenFileName(
            None,
            self.tr("backupManager.importJson.dialog.title"),
            "",
            self.tr("backupManager.importJson.dialog.filter")
        )

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:
            
            backup = json.load(file)

            print(backup)

            backup_data = backup["data"]
            self.data_manager.import_data(backup_data)

            backup_settings = backup["settings"]
            self.settings_manager.import_settings(backup_settings)

    
    # -- CSV --

    def export_csv(self):

        folder_path = QFileDialog.getExistingDirectory(
            None,
            self.tr("backupManager.exportCsv.dialog.title")
        )

        if not folder_path:
            return

        print(self.get_csv_filenames(folder_path))

        file_path_rubber, file_path_blades, file_path_rackets = self.get_csv_filenames(folder_path)
        print("\n",file_path_rubber,"\n",file_path_blades,"\n",file_path_rackets)

        self.export_rubbers_csv(file_path_rubber)
        self.export_blades_csv(file_path_blades)
        self.export_rackets_csv(file_path_rackets)

        success_counter = 0

        for csv_file_path in file_path_rubber, file_path_blades, file_path_rackets:
            csv_file_path = Path(csv_file_path)
        
            if csv_file_path.is_file():
                print("File saved succesfully")
                success_counter += 1

        if success_counter == 3:

            msg = create_information_box(
                None,
                self.tr,
                self.tr("backupManager.exportCsv.success.title"),
                f"{self.tr('backupManager.exportCsv.success.text')}\n\n{csv_file_path}"
            )
            msg.setWindowIcon(
                QIcon(
                    "assets/icons/myracket.ico"
                )
            )
            msg.exec()



    def export_rubbers_csv(self, file_path):

        if not file_path:
            return

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                self.tr("backupManager.exportCsv.rubbers.column.manufacturer"),
                self.tr("backupManager.exportCsv.rubbers.column.name"),
                self.tr("backupManager.exportCsv.rubbers.column.color"),
                self.tr("backupManager.exportCsv.rubbers.column.sponge_thickness"),
                self.tr("backupManager.exportCsv.rubbers.column.notes")
            ])

            for rubber in self.data_manager.get_rubbers():

                writer.writerow([
                    rubber.manufacturer,
                    rubber.name,
                    rubber.color,
                    rubber.sponge_thickness,
                    rubber.notes
                ])

        print("Rubbers finished")


    def export_blades_csv(self, file_path):

        if not file_path:
            return

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                self.tr("backupManager.exportCsv.blades.column.manufacturer"),
                self.tr("backupManager.exportCsv.blades.column.name"),
                self.tr("backupManager.exportCsv.blades.column.gripshape"),
                self.tr("backupManager.exportCsv.blades.column.notes")
            ])

            for blade in self.data_manager.get_blades():

                writer.writerow([
                    blade.manufacturer,
                    blade.name,
                    blade.gripshape,
                    blade.notes
                ])

        print("Blades finished")


    def export_rackets_csv(self, file_path):

        if not file_path:
            return

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                self.tr("backupManager.exportCsv.rackets.column.name"),
                self.tr("backupManager.exportCsv.rackets.column.blade"),
                self.tr("backupManager.exportCsv.rackets.column.fhRubber"),
                self.tr("backupManager.exportCsv.rackets.column.bhRubber"),
                self.tr("backupManager.exportCsv.rackets.column.notes")
            ])

            for racket in self.data_manager.get_rackets():

                blade = self.data_manager.get_blade_by_id(
                    racket.blade_id
                )

                fh = self.data_manager.get_rubber_by_id(
                    racket.forehand_rubber_id
                )

                bh = self.data_manager.get_rubber_by_id(
                    racket.backhand_rubber_id
                )

                writer.writerow([
                    racket.name,

                    blade.full_name
                    if blade else "",

                    fh.name
                    if fh else "",

                    bh.name
                    if bh else "",

                    racket.notes
                ])

        print("Rackets finished")