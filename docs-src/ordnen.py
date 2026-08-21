"""Bereich „Ordnen"."""

BEREICH = {
    "slug": {"de": "ordnen", "en": "organising"},
    "title": {"de": "Ordnen", "en": "Organising"},
    "pages": [
        {
            "slug": {"de": "ordner", "en": "folders"},
            "title": {"de": "Ordner verschachteln", "en": "Nesting folders"},
            "lead": {
                "de": "Ordner so tief, wie du willst. Neue Notizen landen in „Unsortiert“, bis du "
                      "sie einsortierst.",
                "en": "Folders as deep as you like. New notes land in Inbox until you file them.",
            },
            "body": {
                "de": [
                    ("img", "macos-library.png",
                     "Ordnerliste links, die Notizen des gewählten Ordners rechts"),
                    ("h", "Anlegen und verschieben"),
                    ("p", "Unten in der Ordnerspalte liegt „Neuer Ordner“, Tastenkürzel `⌘⇧N`. "
                          "Unterordner entstehen, indem du einen Ordner auf einen anderen ziehst. "
                          "Notizen verschiebst du per Ziehen oder über das Kontextmenü."),
                    ("h", "Unsortiert"),
                    ("p", "„Unsortiert“ ist der Eingang. Alles, was über das Tastenkürzel, das "
                          "Menüleisten-Symbol oder das iPhone-Widget entsteht, liegt zuerst hier."),
                    ("h", "Das Symbol am Ordner"),
                    ("p", "Rechts am Ordner siehst du, ob eine KI ihn lesen darf. Ein Schloss "
                          "heißt gesperrt, das Funkeln heißt freigegeben. Mehr dazu unter "
                          "[Einen Ordner freigeben](../ki-freigeben/ordner-freigeben.html)."),
                ],
                "en": [
                    ("img", "macos-library.png",
                     "The folder list on the left, the notes of the selected folder on the right"),
                    ("h", "Creating and moving"),
                    ("p", "At the bottom of the folder column sits New folder, shortcut `⌘⇧N`. "
                          "Subfolders appear when you drag one folder onto another. Notes move by "
                          "dragging or through the context menu."),
                    ("h", "Inbox"),
                    ("p", "Inbox is the front door. Anything created through the shortcut, the "
                          "menu bar icon or the iPhone widget lands here first."),
                    ("h", "The icon on the folder"),
                    ("p", "To the right of a folder you can see whether an AI may read it. A lock "
                          "means blocked, the sparkle means unlocked. More under "
                          "[Unlocking a folder](../ai-access/unlock-a-folder.html)."),
                ],
            },
        },
        {
            "slug": {"de": "notizfarben", "en": "note-colours"},
            "title": {"de": "Notizfarben", "en": "Note colours"},
            "lead": {
                "de": "Standard plus acht Tönungen. Die Farbe färbt die Notiz, ihren Eintrag in "
                      "der Liste und ihr schwebendes Fenster.",
                "en": "Standard plus eight tints. The colour tints the note, its row in the list "
                      "and its floating window.",
            },
            "body": {
                "de": [
                    ("img", "ios-notes.png",
                     "Notizenliste auf dem iPhone, jede Notiz mit farbiger Markierung"),
                    ("h", "Farbe vergeben"),
                    ("p", "Rechtsklick auf die Notiz in der Liste, dann die Farbe wählen. Zur "
                          "Auswahl stehen Gelb, Grün, Blau, Pink, Orange, Violett, Türkis und Grau, "
                          "dazu „Standard“ ohne Tönung."),
                    ("h", "Farbe für neue Notizen"),
                    ("p", "Unter Einstellungen, Darstellung entscheidest du, was eine neue Notiz "
                          "bekommt: „Standard“, „Zufällig“ aus den acht Tönungen, oder eine feste "
                          "Farbe."),
                    ("note", "Die Farbe ist eine Anzeige-Eigenschaft. Sie geht nicht mit in den "
                             "Markdown-Export, und eine KI sieht sie über den MCP nicht."),
                ],
                "en": [
                    ("img", "ios-notes.png",
                     "The notes list on the iPhone, each note with a colour mark"),
                    ("h", "Setting a colour"),
                    ("p", "Right-click the note in the list, then pick the colour. There is "
                          "yellow, green, blue, pink, orange, purple, teal and grey, plus Standard "
                          "for no tint."),
                    ("h", "Colour for new notes"),
                    ("p", "Under Settings, Appearance you decide what a new note gets: Standard, "
                          "Random out of the eight tints, or one fixed colour."),
                    ("note", "The colour is a display property. It does not travel into the "
                             "Markdown export, and an AI cannot see it over MCP."),
                ],
            },
        },
        {
            "slug": {"de": "favoriten", "en": "favourites"},
            "title": {"de": "Favoriten", "en": "Favourites"},
            "lead": {
                "de": "Ein Stern hebt eine Notiz nach oben und ins Menüleisten-Dropdown.",
                "en": "A star lifts a note to the top and into the menu bar dropdown.",
            },
            "body": {
                "de": [
                    ("p", "Rechtsklick auf die Notiz, „Favorit“, oder im schwebenden Fenster über "
                          "das Menü mit den drei Punkten, Tastenkürzel `⌥⌘F`. Favoriten stehen im "
                          "Dropdown der Menüleiste, sind also aus jeder App zwei Klicks entfernt."),
                    ("note", "Anpinnen und manuelles Sortieren der Liste gibt es bewusst nicht. "
                             "Favoriten sind die eine Ausnahme, weil sie einen konkreten Zweck "
                             "haben: den schnellen Weg über die Menüleiste."),
                ],
                "en": [
                    ("p", "Right-click the note, Favourite, or use the three-dot menu in a "
                          "floating window, shortcut `⌥⌘F`. Favourites appear in the menu bar "
                          "dropdown, so they are two clicks away from any app."),
                    ("note", "Pinning and manual sorting of the list are deliberately absent. "
                             "Favourites are the one exception, because they serve a concrete "
                             "purpose: the quick way in through the menu bar."),
                ],
            },
        },
        {
            "slug": {"de": "suchen", "en": "search"},
            "title": {"de": "Suchen", "en": "Search"},
            "lead": {
                "de": "Volltextsuche über alle Notizen, mit Textausschnitt je Treffer.",
                "en": "Full text search across every note, with a snippet per hit.",
            },
            "body": {
                "de": [
                    ("p", "`⌘F` setzt den Cursor ins Suchfeld oben rechts im Hauptfenster. Getippt "
                          "wird sofort gesucht, über Titel und Inhalt. Jeder Treffer zeigt den "
                          "Ordner und die Stelle, an der der Begriff steht."),
                    ("h", "Was durchsucht wird"),
                    ("ul", [
                        "Titel und Fließtext aller Notizen, auch der archivierten.",
                        "Zellinhalte von Tabellen und Text in Codeblöcken.",
                    ]),
                    ("h", "Was nicht"),
                    ("p", "Text INNERHALB von Bildern und PDF-Anhängen. Eine Texterkennung über "
                          "Anhänge ist für später vorgesehen."),
                ],
                "en": [
                    ("p", "`⌘F` puts the cursor in the search field at the top right of the main "
                          "window. It searches as you type, across titles and content. Every hit "
                          "shows its folder and the place the term appears."),
                    ("h", "What is searched"),
                    ("ul", [
                        "Titles and body text of every note, archived ones included.",
                        "Table cell contents and text inside code blocks.",
                    ]),
                    ("h", "What is not"),
                    ("p", "Text INSIDE images and PDF attachments. Text recognition across "
                          "attachments is planned for later."),
                ],
            },
        },
        {
            "slug": {"de": "archiv", "en": "archive"},
            "title": {"de": "Archiv", "en": "Archive"},
            "lead": {
                "de": "Für alles, was fertig ist, aber nicht weg soll.",
                "en": "For everything that is finished but should not disappear.",
            },
            "body": {
                "de": [
                    ("img", "macos-archiv.png",
                     "Der Archiv-Bereich mit der Ordnerstruktur des Archivs in der Seitenleiste"),
                    ("p", "Rechtsklick auf eine Notiz, „Archivieren“. Sie verschwindet aus der "
                          "Ordnerliste und liegt unter „Archiv“ in der Seitenleiste. Ganze Ordner "
                          "lassen sich mitsamt Inhalt archivieren."),
                    ("h", "Zurückholen"),
                    ("p", "Im Archiv Notizen auswählen und „Wiederherstellen“ wählen. Mehrere "
                          "gleichzeitig geht auch: mit ⌘ oder ⇧ auswählen, `⌘A` wählt alle."),
                    ("note", "Archivierte Notizen zählen gegen die Grenze der kostenlosen Version "
                             "mit. Archivieren macht also nicht Platz für neue Notizen; löschen "
                             "und den Papierkorb leeren schon."),
                ],
                "en": [
                    ("img", "macos-archiv.png",
                     "The archive view with the archived folder structure in the sidebar"),
                    ("p", "Right-click a note, Archive. It leaves the folder list and sits under "
                          "Archive in the sidebar. Whole folders can be archived with their "
                          "contents."),
                    ("h", "Bringing it back"),
                    ("p", "Select notes in the archive and choose Restore. Several at once works "
                          "too: select with ⌘ or ⇧, and `⌘A` selects all."),
                    ("note", "Archived notes still count towards the free version's limit. "
                             "Archiving does not make room for new notes; deleting and emptying "
                             "the trash does."),
                ],
            },
        },
        {
            "slug": {"de": "papierkorb", "en": "trash"},
            "title": {"de": "Papierkorb und 30 Tage", "en": "Trash and 30 days"},
            "lead": {
                "de": "Gelöschte Notizen liegen im Papierkorb, bis die Aufbewahrungszeit abläuft.",
                "en": "Deleted notes sit in the trash until the retention period runs out.",
            },
            "body": {
                "de": [
                    ("img", "macos-papierkorb.png",
                     "Der Papierkorb mit dem Hinweis auf die Aufbewahrungsfrist und einer gelöschten "
                     + "Notiz samt Restlaufzeit"),
                    ("p", "Standardmäßig 30 Tage. Die Frist stellst du unter Einstellungen, "
                          "Allgemein, „Papierkorb, Aufbewahrung“ ein. Danach löscht NoteBay "
                          "endgültig."),
                    ("h", "Wiederherstellen und endgültig löschen"),
                    ("p", "Im Papierkorb wählst du Notizen aus und stellst sie wieder her oder "
                          "löschst sie endgültig. Mehrfachauswahl über ⌘ und ⇧, `⌘A` wählt alle, "
                          "„Papierkorb leeren“ räumt alles auf einmal weg."),
                    ("note", "Eine KI hat über den MCP keinen Zugriff auf den Papierkorb, und es "
                             "gibt dort keine Lösch-Werkzeuge."),
                ],
                "en": [
                    ("img", "macos-papierkorb.png",
                     "The trash with the retention notice and a deleted note showing its remaining days"),
                    ("p", "Thirty days by default. You set the period under Settings, General, "
                          "Trash, Retention. After that NoteBay deletes for good."),
                    ("h", "Restoring and deleting for good"),
                    ("p", "In the trash you select notes and either restore them or delete them "
                          "permanently. Multi-select with ⌘ and ⇧, `⌘A` selects all, and Empty "
                          "trash clears everything at once."),
                    ("note", "An AI has no access to the trash over MCP, and there are no delete "
                             "tools there."),
                ],
            },
        },
    ],
}
