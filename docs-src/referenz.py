"""Bereich „Referenz" — Tastenkürzel, Export, Kontakt. Kürzel sind am Code abgelesen
(NoteBayApp.swift, SearchCommands.swift, FolderTreeView.swift, FloatingNoteContentView.swift)."""

KUERZEL = {
    "de": [
        ("⌥⌘N", "Neue schwebende Notiz, systemweit (einstellbar)"),
        ("⌘N", "Neue Notiz im Hauptfenster"),
        ("⌘⇧N", "Neuer Ordner auf oberster Ebene"),
        ("⌘F", "Suche"),
        ("⌘⇧F", "Suche (zweites Kürzel, gleiche Wirkung)"),
        ("⌘B", "Fett"),
        ("⌘I", "Kursiv"),
        ("⌘⇧X", "Durchgestrichen"),
        ("⌘⇧V", "Einsetzen und Stil anpassen"),
        ("⌘Z", "Widerrufen"),
        ("⌘⇧Z", "Wiederholen"),
        ("⌘A", "Alles auswählen, auch in Archiv und Papierkorb"),
        ("⌘W", "Fenster schließen"),
        ("⌘,", "Einstellungen"),
        ("⌘?", "Hilfe"),
        ("⌥⌘F", "Favorit, im schwebenden Fenster"),
        ("⌥⌘T", "Transparenz, im schwebenden Fenster"),
        ("Tab", "In Listen einrücken, in Tabellen zur nächsten Zelle"),
        ("Esc", "Slash-Menü schließen"),
    ],
    "en": [
        ("⌥⌘N", "New floating note, system wide (configurable)"),
        ("⌘N", "New note in the main window"),
        ("⌘⇧N", "New folder at the top level"),
        ("⌘F", "Search"),
        ("⌘⇧F", "Search (second shortcut, same effect)"),
        ("⌘B", "Bold"),
        ("⌘I", "Italic"),
        ("⌘⇧X", "Strikethrough"),
        ("⌘⇧V", "Paste and match style"),
        ("⌘Z", "Undo"),
        ("⌘⇧Z", "Redo"),
        ("⌘A", "Select all, including in archive and trash"),
        ("⌘W", "Close window"),
        ("⌘,", "Settings"),
        ("⌘?", "Help"),
        ("⌥⌘F", "Favourite, in a floating window"),
        ("⌥⌘T", "Transparency, in a floating window"),
        ("Tab", "Indent in lists, next cell in tables"),
        ("Esc", "Close the slash menu"),
    ],
}

BEREICH = {
    "slug": {"de": "referenz", "en": "reference"},
    "title": {"de": "Referenz", "en": "Reference"},
    "pages": [
        {
            "slug": {"de": "tastenkuerzel", "en": "shortcuts"},
            "title": {"de": "Tastenkürzel", "en": "Keyboard shortcuts"},
            "lead": {
                "de": "Alles auf einer Seite. Der globale Hotkey lässt sich ändern, die übrigen "
                      "Kürzel sind fest.",
                "en": "Everything on one page. The global shortcut can be changed, the rest are "
                      "fixed.",
            },
            "body": {
                "de": [("kbd", KUERZEL["de"]),
                       ("note", "`⌥⌘N` wirkt auch, wenn NoteBay im Hintergrund ist. Kollidiert es "
                                "mit einer anderen App, änderst du es unter Einstellungen, "
                                "Allgemein.")],
                "en": [("kbd", KUERZEL["en"]),
                       ("note", "`⌥⌘N` works while NoteBay is in the background. If it clashes "
                                "with another app, change it under Settings, General.")],
            },
        },
        {
            "slug": {"de": "export", "en": "export"},
            "title": {"de": "Bibliothek exportieren", "en": "Exporting your library"},
            "lead": {
                "de": "Die ganze Bibliothek als Markdown-Ordnerstruktur. Keine geschlossene Tür.",
                "en": "The whole library as a folder tree of Markdown. No closed door.",
            },
            "body": {
                "de": [
                    ("p", "Unter Ablage, „Bibliothek exportieren …“, oder in den Einstellungen "
                          "unter Daten. Du wählst einen Zielordner, NoteBay schreibt hinein."),
                    ("h", "Was entsteht"),
                    ("ul", [
                        "Ordner werden Verzeichnisse, Notizen werden `.md`-Dateien.",
                        "Anhänge liegen als Dateien daneben, mit relativen Verweisen.",
                        "Überschriften, Listen, Checklisten, Zitate, Codeblöcke und Tabellen "
                        "stehen als gängiges Markdown darin.",
                    ]),
                    ("h", "Was verloren geht"),
                    ("p", "Der Export ist verlustbehaftet, und NoteBay sagt das vorher. Die "
                          "Spaltenbreiten von Tabellen und die Hintergrundfarbe der Notiz gehen "
                          "nicht mit; Markdown kennt beides nicht. Inhalt und Struktur bleiben "
                          "vollständig."),
                    ("note", "Eine einzelne Notiz exportierst du im schwebenden Fenster über das "
                             "Menü mit den drei Punkten."),
                ],
                "en": [
                    ("p", "Under File, Export library …, or in the settings under Data. You pick a "
                          "target folder and NoteBay writes into it."),
                    ("h", "What you get"),
                    ("ul", [
                        "Folders become directories, notes become `.md` files.",
                        "Attachments sit next to them as files, with relative links.",
                        "Headings, lists, checklists, quotes, code blocks and tables come out as "
                        "ordinary Markdown.",
                    ]),
                    ("h", "What is lost"),
                    ("p", "The export is lossy, and NoteBay says so beforehand. Table column "
                          "widths and the note's background colour do not travel; Markdown has "
                          "neither. Content and structure survive in full."),
                    ("note", "To export a single note, use the three-dot menu in its floating "
                             "window."),
                ],
            },
        },
        {
            "slug": {"de": "kontakt", "en": "contact"},
            "title": {"de": "Kontakt", "en": "Contact"},
            "lead": {
                "de": "Fehler, Wünsche, Fragen: eine Adresse, ein Mensch.",
                "en": "Bugs, wishes, questions: one address, one person.",
            },
            "body": {
                "de": [
                    ("p", "[reinke.support@gmail.com](mailto:reinke.support@gmail.com). NoteBay "
                          "wird von Gregory Reinke als Privatperson entwickelt und vertrieben."),
                    ("h", "Was bei einem Fehler hilft"),
                    ("ul", [
                        "Was du getan hast, in der Reihenfolge, in der du es getan hast.",
                        "Was du erwartet hast und was stattdessen passiert ist.",
                        "macOS- beziehungsweise iOS-Version und die NoteBay-Version.",
                        "Bei Sync-Problemen: die Meldung aus Einstellungen, Allgemein.",
                    ]),
                    ("p", "Im schwebenden Fenster liegt unter dem Menü mit den drei Punkten "
                          "„Problem melden“, das den Weg abkürzt."),
                    ("note", "Rechtliches: [Impressum](~/legal/impressum.html) und "
                             "[Datenschutz](~/legal/privacy.html)."),
                ],
                "en": [
                    ("p", "[reinke.support@gmail.com](mailto:reinke.support@gmail.com). NoteBay is "
                          "developed and sold by Gregory Reinke as a private individual."),
                    ("h", "What helps with a bug report"),
                    ("ul", [
                        "What you did, in the order you did it.",
                        "What you expected and what happened instead.",
                        "Your macOS or iOS version and the NoteBay version.",
                        "For sync trouble: the message from Settings, General.",
                    ]),
                    ("p", "In a floating window the three-dot menu has Report a problem, which "
                          "shortens the route."),
                    ("note", "Legal: [Impressum](~/legal/impressum.html) and "
                             "[Privacy](~/legal/privacy.html)."),
                ],
            },
        },
    ],
}
