"""Bereich „Synchronisieren"."""

BEREICH = {
    "slug": {"de": "synchronisieren", "en": "syncing"},
    "title": {"de": "Synchronisieren", "en": "Syncing"},
    "pages": [
        {
            "slug": {"de": "wie-der-sync-arbeitet", "en": "how-sync-works"},
            "title": {"de": "Wie der iCloud-Sync arbeitet", "en": "How iCloud sync works"},
            "lead": {
                "de": "Über deine private iCloud, ohne Konto bei uns und ohne Server bei uns.",
                "en": "Through your own private iCloud, with no account and no server at our end.",
            },
            "body": {
                "de": [
                    ("p", "NoteBay legt seine Daten in der privaten Datenbank deines "
                          "iCloud-Kontos ab. Wir sehen davon nichts; es gibt keinen "
                          "NoteBay-Server, über den etwas laufen würde."),
                    ("h", "Zuerst lokal"),
                    ("p", "Der komplette Datenbestand liegt auf dem Gerät. Erfassen, Bearbeiten "
                          "und Suchen funktionieren ohne Internet. Der Sync holt Änderungen nach, "
                          "sobald wieder eine Verbindung besteht."),
                    ("h", "Ein Datensatz je Block"),
                    ("p", "NoteBay synchronisiert nicht die ganze Notiz als einen Klumpen, sondern "
                          "jeden Block einzeln. Bearbeiten zwei Geräte verschiedene Absätze "
                          "derselben Notiz, gibt es keinen Konflikt. Beim selben Absatz gewinnt "
                          "die spätere Änderung."),
                    ("note", "Weil die Synchronisierung an iCloud hängt, gibt es NoteBay nicht für "
                             "Windows, Android oder im Browser. Das ist eine bewusste "
                             "Entscheidung, keine Lücke."),
                ],
                "en": [
                    ("p", "NoteBay stores its data in the private database of your iCloud account. "
                          "We see none of it; there is no NoteBay server in the middle."),
                    ("h", "Local first"),
                    ("p", "The whole library lives on the device. Capturing, editing and searching "
                          "work without a connection. Sync catches up as soon as there is one."),
                    ("h", "One record per block"),
                    ("p", "NoteBay does not sync a note as one lump but each block on its own. If "
                          "two devices edit different paragraphs of the same note, there is no "
                          "conflict. On the same paragraph, the later edit wins."),
                    ("note", "Because syncing rests on iCloud, there is no NoteBay for Windows, "
                             "Android or the browser. That is a deliberate decision, not a gap."),
                ],
            },
        },
        {
            "slug": {"de": "zwei-geraete", "en": "two-devices"},
            "title": {"de": "Zwei Geräte einrichten", "en": "Setting up two devices"},
            "lead": {
                "de": "Dieselbe Apple-ID auf beiden Geräten, iCloud Drive an, fertig.",
                "en": "The same Apple ID on both devices, iCloud Drive on, done.",
            },
            "body": {
                "de": [
                    ("ol", [
                        "NoteBay auf beiden Geräten installieren.",
                        "Auf beiden prüfen, dass dieselbe Apple-ID angemeldet ist.",
                        "Auf beiden prüfen, dass iCloud Drive aktiv ist.",
                        "Auf dem einen Gerät eine Notiz anlegen und ein paar Sekunden warten.",
                    ]),
                    ("p", "Beim ersten Lauf überträgt NoteBay den vorhandenen Bestand. Bei vielen "
                          "Notizen mit Bildern dauert das ein paar Minuten; die App ist währenddessen "
                          "benutzbar."),
                    ("h", "Wo du den Zustand siehst"),
                    ("p", "Auf dem Mac unter Einstellungen, Allgemein, Abschnitt „Sync über "
                          "iCloud“. Dort steht, ob das iCloud-Konto verfügbar ist, und der letzte "
                          "Fehler, falls es einen gab. Auf dem iPhone in den Einstellungen der App."),
                ],
                "en": [
                    ("ol", [
                        "Install NoteBay on both devices.",
                        "Check that both are signed in to the same Apple ID.",
                        "Check that iCloud Drive is enabled on both.",
                        "Create a note on one device and wait a few seconds.",
                    ]),
                    ("p", "On the first run NoteBay transfers what is already there. With many "
                          "notes and images that takes a few minutes; the app stays usable "
                          "meanwhile."),
                    ("h", "Where to see the state"),
                    ("p", "On the Mac under Settings, General, section iCloud sync. It shows "
                          "whether the iCloud account is available, and the last error if there "
                          "was one. On the iPhone, in the app's settings."),
                ],
            },
        },
        {
            "slug": {"de": "wenn-nichts-ankommt", "en": "when-nothing-arrives"},
            "title": {"de": "Wenn nichts ankommt", "en": "When nothing arrives"},
            "lead": {
                "de": "Der Reihe nach durchgehen. In den meisten Fällen liegt es an einer der "
                      "ersten drei Zeilen.",
                "en": "Work down the list. Most of the time it is one of the first three lines.",
            },
            "body": {
                "de": [
                    ("ol", [
                        "Sind beide Geräte mit **derselben** Apple-ID angemeldet?",
                        "Ist iCloud Drive auf beiden aktiv?",
                        "Ist auf dem iPhone der Stromsparmodus an? Der verzögert Hintergrund-"
                        "übertragungen.",
                        "Steht unter Einstellungen, Allgemein ein letzter Sync-Fehler?",
                        "Ist das iCloud-Kontingent voll? Große Bildanhänge zählen dagegen.",
                    ]),
                    ("h", "Wenn das alles stimmt"),
                    ("p", "Beide Apps einmal vollständig beenden und neu starten. Bringt das "
                          "nichts, hilf uns mit der Fehlermeldung aus den Einstellungen weiter: "
                          "[reinke.support@gmail.com](mailto:reinke.support@gmail.com)."),
                    ("note", "Notizen gehen dabei nicht verloren. Was auf einem Gerät steht, "
                             "bleibt dort, auch wenn die Übertragung hängt."),
                ],
                "en": [
                    ("ol", [
                        "Are both devices signed in to **the same** Apple ID?",
                        "Is iCloud Drive enabled on both?",
                        "Is Low Power Mode on on the iPhone? It delays background transfers.",
                        "Does Settings, General show a last sync error?",
                        "Is your iCloud storage full? Large image attachments count against it.",
                    ]),
                    ("h", "If all of that is fine"),
                    ("p", "Quit both apps completely and start them again. If that changes "
                          "nothing, send us the error message from the settings and we will look "
                          "into it: "
                          "[reinke.support@gmail.com](mailto:reinke.support@gmail.com)."),
                    ("note", "No notes are lost in the meantime. What is on a device stays there, "
                             "even while the transfer is stuck."),
                ],
            },
        },
    ],
}
