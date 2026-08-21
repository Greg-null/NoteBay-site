"""Bereich „Schnell erfassen"."""

BEREICH = {
    "slug": {"de": "schnell-erfassen", "en": "quick-capture"},
    "title": {"de": "Schnell erfassen", "en": "Quick capture"},
    "pages": [
        {
            "slug": {"de": "menueleiste-und-kuerzel", "en": "menu-bar-and-shortcut"},
            "title": {"de": "Menüleiste und Tastenkürzel", "en": "Menu bar and shortcut"},
            "lead": {
                "de": "`⌥⌘N` öffnet eine leere Notiz über dem, was du gerade tust. Zwei Sätze "
                      "tippen, Fenster zu, weiter.",
                "en": "`⌥⌘N` opens an empty note over whatever you are doing. Type two sentences, "
                      "close it, carry on.",
            },
            "body": {
                "de": [
                    ("img", "macos-quick-note.png",
                     "Eine kurze NoteBay-Notiz als eigenes kleines Fenster"),
                    ("h", "Das Dropdown in der Menüleiste"),
                    ("p", "Ein Klick auf das NoteBay-Symbol zeigt: „Neue Notiz“, deine zuletzt "
                          "bearbeiteten Notizen beziehungsweise Favoriten, „App öffnen“, die "
                          "Einstellungen und die Hilfe. Von hier aus bist du in zwei Klicks in "
                          "jeder kürzlich benutzten Notiz."),
                    ("h", "Wahltaste-Klick"),
                    ("p", "Ein Klick mit gehaltener Wahltaste (⌥) überspringt das Dropdown und "
                          "löst direkt eine Aktion aus. Welche das ist, stellst du unter "
                          "Einstellungen, Allgemein ein; ab Werk ist es „Neue schwebende Notiz“."),
                    ("h", "Der globale Hotkey"),
                    ("p", "`⌥⌘N` wirkt systemweit, auch wenn NoteBay gar nicht im Vordergrund ist. "
                          "Wenn das Kürzel mit einer anderen App kollidiert, änderst du es unter "
                          "Einstellungen, Allgemein, „Globaler Hotkey“."),
                    ("note", "Damit der Hotkey greift, muss NoteBay laufen. Wer ihn ständig "
                             "braucht, schaltet „Bei Anmeldung starten“ ein."),
                ],
                "en": [
                    ("img", "macos-quick-note.png",
                     "A short NoteBay note as its own small window"),
                    ("h", "The menu bar dropdown"),
                    ("p", "Clicking the NoteBay icon shows New note, your recently edited notes or "
                          "favourites, Open app, Settings and Help. From here you are two clicks "
                          "away from any note you used lately."),
                    ("h", "Option-click"),
                    ("p", "Holding Option (⌥) while clicking skips the dropdown and runs one "
                          "action directly. Which one is up to you, under Settings, General; out "
                          "of the box it is New floating note."),
                    ("h", "The global shortcut"),
                    ("p", "`⌥⌘N` works system wide, even when NoteBay is not in front. If it "
                          "clashes with another app, change it under Settings, General, Global "
                          "shortcut."),
                    ("note", "The shortcut needs NoteBay to be running. If you rely on it, turn on "
                             "Launch at login."),
                ],
            },
        },
        {
            "slug": {"de": "iphone-widget", "en": "iphone-widget"},
            "title": {"de": "Das iPhone-Widget", "en": "The iPhone widget"},
            "lead": {
                "de": "Ein Tipp auf dem Home-Bildschirm legt eine neue Notiz an, ohne dass du die "
                      "App erst suchen musst.",
                "en": "One tap on the home screen starts a new note, without hunting for the app "
                      "first.",
            },
            "body": {
                "de": [
                    ("h", "Widget hinzufügen"),
                    ("p", "Auf dem Home-Bildschirm lange auf eine freie Fläche tippen, dann auf "
                          "„Bearbeiten“ und „Widget hinzufügen“. Unter NoteBay findest du das "
                          "Widget zum schnellen Erfassen."),
                    ("h", "Was der Tipp tut"),
                    ("p", "Er öffnet NoteBay mit einer neuen, leeren Notiz und dem Cursor im "
                          "Textfeld. Die Notiz landet in „Unsortiert“, bis du sie in einen Ordner "
                          "verschiebst."),
                    ("note", "Schwebende Fenster gibt es nur auf dem Mac. Das ist keine Lücke, "
                             "sondern iOS: dort gibt es keine freien Fenster über anderen Apps."),
                ],
                "en": [
                    ("h", "Adding the widget"),
                    ("p", "Long-press an empty spot on your home screen, then tap Edit and Add "
                          "widget. Under NoteBay you will find the quick capture widget."),
                    ("h", "What the tap does"),
                    ("p", "It opens NoteBay with a new, empty note and the cursor in the text "
                          "field. The note lands in Inbox until you move it into a folder."),
                    ("note", "Floating windows are a Mac thing. That is not an omission but iOS: "
                             "there are no free-floating windows over other apps there."),
                ],
            },
        },
    ],
}
