"""Bereich „Vollversion"."""

BEREICH = {
    "slug": {"de": "vollversion", "en": "full-version"},
    "title": {"de": "Vollversion", "en": "Full version"},
    "pages": [
        {
            "slug": {"de": "zehn-notizen-grenze", "en": "ten-note-limit"},
            "title": {"de": "Die Grenze von 10 Notizen", "en": "The limit of 10 notes"},
            "lead": {
                "de": "Die kostenlose Version kann alles, nur nicht mehr als zehn Notizen.",
                "en": "The free version does everything, it just stops at ten notes.",
            },
            "body": {
                "de": [
                    ("p", "Sync, Export, Archiv, KI-Zugriff, schwebende Fenster, Transparenz, "
                          "Farben, Tabellen, Bilder: alles unbeschränkt. Die einzige Grenze ist "
                          "die Zahl der Notizen."),
                    ("h", "Was mitzählt"),
                    ("p", "Aktive, archivierte und im Papierkorb liegende Notizen zählen "
                          "**zusammen**. Archivieren schafft also keinen Platz. Wer Luft braucht "
                          "und nichts kaufen will, löscht Notizen und leert den Papierkorb."),
                    ("h", "Was passiert an der Grenze"),
                    ("p", "Beim Versuch, die elfte Notiz anzulegen, erscheint das Kauf-Fenster. "
                          "Vorhandene Notizen bleiben vollständig bearbeitbar; es wird nichts "
                          "gesperrt und nichts abgeschnitten."),
                    ("note", "Auch ein KI-Assistent stößt an dieselbe Grenze: `create_note` "
                             "antwortet dann mit `note_limit_reached`."),
                ],
                "en": [
                    ("p", "Sync, export, archive, AI access, floating windows, transparency, "
                          "colours, tables, images: all unlimited. The only limit is the number of "
                          "notes."),
                    ("h", "What counts"),
                    ("p", "Active, archived and trashed notes count **together**. Archiving "
                          "therefore makes no room. If you need space and would rather not buy, "
                          "delete notes and empty the trash."),
                    ("h", "What happens at the limit"),
                    ("p", "Trying to create the eleventh note brings up the purchase window. "
                          "Existing notes stay fully editable; nothing is locked and nothing is "
                          "cut off."),
                    ("note", "An AI assistant hits the same limit: `create_note` then answers with "
                             "`note_limit_reached`."),
                ],
            },
        },
        {
            "slug": {"de": "kaufen-und-wiederherstellen", "en": "buy-and-restore"},
            "title": {"de": "Kaufen und wiederherstellen", "en": "Buying and restoring"},
            "lead": {
                "de": "Ein Kauf, 2,99 €, gültig für Mac und iPhone. Kein Abo.",
                "en": "One purchase, €2.99, valid on Mac and iPhone. No subscription.",
            },
            "body": {
                "de": [
                    ("h", "Kaufen"),
                    ("img", "macos-kauf.png",
                     "Das Kauf-Fenster über der Bibliothek, mit Preis und Kauf-wiederherstellen-Link"),
                    ("p", "Im Kauf-Fenster oder unter Einstellungen, Daten, Abschnitt „Kauf“. Die "
                          "Abwicklung läuft über den App Store; NoteBay sieht keine "
                          "Zahlungsdaten."),
                    ("h", "Auf beiden Geräten"),
                    ("p", "Es ist ein Universal Purchase: gekauft auf dem Mac heißt freigeschaltet "
                          "auf dem iPhone, und umgekehrt. Familienfreigabe ist aktiv, der Kauf "
                          "gilt also auch für die Personen in deiner Familiengruppe."),
                    ("h", "Wiederherstellen"),
                    ("p", "Nach einer Neuinstallation oder auf einem neuen Gerät: im Kauf-Fenster "
                          "„Kauf wiederherstellen“, oder in den Einstellungen an derselben Stelle. "
                          "Voraussetzung ist dieselbe Apple-ID."),
                    ("note", "Kein Abo heißt: es gibt nichts zu kündigen, und der Preis kommt nicht "
                             "wieder."),
                ],
                "en": [
                    ("h", "Buying"),
                    ("img", "macos-kauf.png",
                     "The purchase window above the library, with the price and the restore link"),
                    ("p", "From the purchase window, or under Settings, Data, section Purchase. "
                          "The App Store handles it; NoteBay never sees payment details."),
                    ("h", "On both devices"),
                    ("p", "It is a universal purchase: bought on the Mac means unlocked on the "
                          "iPhone, and the other way round. Family Sharing is on, so the purchase "
                          "covers the people in your family group as well."),
                    ("h", "Restoring"),
                    ("p", "After a reinstall or on a new device: Restore purchase in the purchase "
                          "window, or the same place in the settings. It needs the same Apple ID."),
                    ("note", "No subscription means there is nothing to cancel, and the price does "
                             "not come round again."),
                ],
            },
        },
    ],
}
