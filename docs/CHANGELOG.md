## **MyRacket – Changelog**



#### **until 0.6.5 (first public release)**

* Designed the application's architecture and user interface
* Introduced dataclasses for rubbers, blades, and rackets
* Implemented core data management functionality

  * Added rubber management (create, edit, delete)
  * Added blade management (create, edit, delete)
  * Added racket Management (create)
* Added application settings

  * Username customization
  * Application reset
  * Backup export and Import; CSV data export
* Improved compatibility and overall stability
* Improved user experience and interface Consistency



#### **0.7.0**

* Added internationalization (i18n) infrastructure with German and English language support; replaced hard-coded UI strings

  * Some selectors with databacked options are not translated yet
* Added a language selection to the Settings



#### **0.7.1**

* Refactored username handling and update greeting logic in dashboard

  * Username on dashboard now gets updated if it was changed
* Completed centralisation of help Dialogs



#### **0.7.2**

* Modified databacked selection items (QComboBox) and replaced them with i18n strings + data for each item

  * i18n infrastructure now fully applied
* Changed data entry (material.json) to internal key instead of item Name
* Added english versions of the help visuals
* Added data format in material.json and settings format in settings.json

  * Will be used to avoid importing data/settings in old Format in near future



#### **0.7.3**

* Added logging utility (currently only used in 'main')
* Refactored JSON import process to handle cancelations of the file dialog without errors
* Adjusted the color handling of the racket visuals to fit the new internal Color designations
* Added usage-check functions for rubbers and blades that blocks the deletion of ones currently used in Rackets
* Refactored racket cards as an external class
* Added functions to edit and delete rackets via context menu



#### **0.7.4**

* Restructured ui folder into subdirectories for dialogs, elements and tabs
* Introduced a new style.qss file for centralized styling management across the application
* Enhanced the dashboard to include active racket and material info displays
* Implemented active/inactive racket management in RacketsPage with context menu options
* Updated HelpDialog and EditRubberDialog for improved UI Consistency
* Added placeholder card to dashboard to fill up the remaining Slot



#### **0.7.5**

* Added playtime attributes to blade and rubber dataclasses
* Implemented dialog for adding playtime including preset buttons
* Remade the remaining card on the dashboard to display playtime information for the active racket
* Improved signal connections throughout the application
* Added settings initialisation to detect damaged/incompatible files and reset settings in case
* Added "view details" dialogs to rubbers and blades in their lists

  * Connected to context menu option and as double click action
* Updated import from JSON method to also load the set language and active racket



#### **0.7.6**

* Added french language support including help visuals (based on AI translations; improvements welcome!)
* Added custom message boxes to avoid untranslated button texts of standard QMessageBox
* Added edit button to the detail-dialogs that open the edit dialog
* Added double click action to racket cards to set it as active/inactive
* Refactored CSV column titles to i18n-strings
* Added state info to detail-dialogs for blades and rubbers (not mounted / mounted in: \[racket name])

