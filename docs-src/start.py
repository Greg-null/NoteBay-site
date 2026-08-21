"""Bereich „Erste Schritte". Inhalte geprüft gegen plan/store/funktionsfakten.md."""

BEREICH = {
    "slug": {"de": "erste-schritte", "en": "getting-started"},
    "title": {"de": "Erste Schritte", "en": "Getting started"},
    "pages": [
        {
            "slug": {"de": "was-notebay-ist", "en": "what-notebay-is"},
            "title": {"de": "Was NoteBay ist", "en": "What NoteBay is"},
            "lead": {
                "de": "Eine Notiz-App mit einer echten Bibliothek, aus der jede Notiz auf Wunsch "
                      "ein kleines Fenster wird, das über deiner Arbeit liegen bleibt.",
                "en": "A notes app with a real library, where any note can become a small window "
                      "that stays above the work you are doing.",
            },
            "body": {
                "de": [
                    ("p", "Zettel-Apps halten eine Notiz über der Arbeit, hören aber bei einem "
                          "Textfeld auf: keine Ordner, keine Suche, oft nur auf einer Plattform. "
                          "Vollwertige Notiz-Apps können all das, machen aus einer Notiz aber einen "
                          "Bildschirm, den du aufrufst, statt ein Fenster, das liegen bleibt."),
                    ("p", "NoteBay sitzt dazwischen. Verschachtelte Ordner, Volltextsuche, Blöcke, "
                          "Tabellen, Bilder und Farben, und jede Notiz davon wird auf Wunsch zu "
                          "einem schwebenden Fenster."),
                    ("h", "Was dazugehört"),
                    ("ul", [
                        "**Schwebende Fenster** auf dem Mac, mit einstellbarer Deckkraft.",
                        "**Block-Editor** mit Überschriften, Listen, Checklisten, Zitaten, Code, "
                        "Trennlinien, Bildern und Tabellen.",
                        "**Bibliothek** mit beliebig tief verschachtelten Ordnern, Favoriten, "
                        "Volltextsuche, Archiv und Papierkorb.",
                        "**Sync über deine eigene iCloud**, ohne Konto bei uns.",
                        "**KI-Zugriff über MCP**, freigegeben pro Ordner, standardmäßig gesperrt.",
                    ]),
                    ("h", "Was nicht dazugehört"),
                    ("p", "Kein Abo und keine Werbung. Keine Web-, Windows- oder Android-Version. "
                          "Keine Handschrift, keine Erinnerungen, keine Aufgaben mit Datum. Eine "
                          "iPad-Fassung und das Teilen einzelner Notizen sind für später geplant."),
                    ("note", "NoteBay läuft auf dem Mac ab macOS 15 und auf dem iPhone ab iOS 18. "
                             "Ein Kauf gilt für beide Geräte."),
                ],
                "en": [
                    ("p", "Sticky-note apps keep a note above your work but stop at a text field: "
                          "no folders, no search, often only on one platform. Full notes apps do "
                          "all of that, but turn a note into a screen you visit rather than a "
                          "window that stays put."),
                    ("p", "NoteBay sits in between. Nested folders, full text search, blocks, "
                          "tables, images and colours, and any of those notes can become a "
                          "floating window."),
                    ("h", "What is included"),
                    ("ul", [
                        "**Floating windows** on the Mac, with adjustable opacity.",
                        "**A block editor** with headings, lists, checklists, quotes, code, "
                        "dividers, images and tables.",
                        "**A library** with folders nested as deep as you like, favourites, full "
                        "text search, archive and trash.",
                        "**Sync through your own iCloud**, with no account at our end.",
                        "**AI access over MCP**, unlocked per folder and blocked by default.",
                    ]),
                    ("h", "What is not"),
                    ("p", "No subscription and no ads. No web, Windows or Android version. No "
                          "handwriting, no reminders, no dated tasks. An iPad version and sharing "
                          "single notes are planned for later."),
                    ("note", "NoteBay runs on macOS 15 and later and on iOS 18 and later. One "
                             "purchase covers both."),
                ],
            },
        },
        {
            "slug": {"de": "installieren", "en": "install"},
            "title": {"de": "Installieren und einrichten", "en": "Install and set up"},
            "lead": {
                "de": "Aus dem App Store laden, starten, fertig. Es gibt kein Konto anzulegen und "
                      "nichts zu konfigurieren.",
                "en": "Get it from the App Store, launch it, done. There is no account to create "
                      "and nothing to configure.",
            },
            "body": {
                "de": [
                    ("h", "Auf dem Mac"),
                    ("p", "Nach dem ersten Start liegt das NoteBay-Symbol in der Menüleiste. Ein "
                          "Klick öffnet ein Dropdown mit „Neue Notiz“, deinen zuletzt bearbeiteten "
                          "Notizen, „App öffnen“, den Einstellungen und der Hilfe."),
                    ("img", "macos-einstellungen.png",
                     "Die Einstellungen, Bereich Allgemein: globaler Hotkey, Start und Menüleiste, "
                     + "Papierkorb-Aufbewahrung, iCloud-Status"),
                    ("p", "Wenn NoteBay bei der Anmeldung mitstarten soll, findest du den Schalter "
                          "unter Einstellungen, Allgemein, „Bei Anmeldung starten“."),
                    ("h", "Auf dem iPhone"),
                    ("p", "Dieselbe App aus dem App Store. Wer schon auf dem Mac gekauft hat, hat "
                          "auch hier die Vollversion; es ist ein Kauf für beide Geräte."),
                    ("h", "Sync einschalten"),
                    ("p", "Nichts einzuschalten. NoteBay nutzt die iCloud, in der dein Gerät "
                          "ohnehin angemeldet ist. Solange auf beiden Geräten dieselbe Apple-ID "
                          "angemeldet ist und iCloud Drive aktiv ist, läuft der Sync."),
                    ("note", "Alles funktioniert auch ohne Internet. NoteBay hält den ganzen "
                             "Datenbestand lokal und holt Änderungen nach, sobald wieder eine "
                             "Verbindung besteht."),
                ],
                "en": [
                    ("h", "On the Mac"),
                    ("p", "After the first launch the NoteBay icon sits in your menu bar. Clicking "
                          "it opens a dropdown with New note, your recently edited notes, Open "
                          "app, Settings and Help."),
                    ("img", "macos-einstellungen.png",
                     "The settings, General section: global shortcut, launch and menu bar, trash "
                     + "retention, iCloud status"),
                    ("p", "If you want NoteBay to start with your Mac, the switch is under "
                          "Settings, General, Launch at login."),
                    ("h", "On the iPhone"),
                    ("p", "The same app from the App Store. If you already bought the full version "
                          "on the Mac you have it here too; it is one purchase for both."),
                    ("h", "Turning on sync"),
                    ("p", "There is nothing to turn on. NoteBay uses the iCloud account your "
                          "device is already signed in to. As long as both devices use the same "
                          "Apple ID and have iCloud Drive enabled, sync runs."),
                    ("note", "Everything works offline as well. NoteBay keeps the whole library "
                             "locally and catches up as soon as there is a connection again."),
                ],
            },
        },
    ],
}
