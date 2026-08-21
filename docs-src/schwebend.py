"""Bereich „Schwebende Fenster" — der Kern der App."""

BEREICH = {
    "slug": {"de": "schwebende-fenster", "en": "floating-windows"},
    "title": {"de": "Schwebende Fenster", "en": "Floating windows"},
    "pages": [
        {
            "slug": {"de": "notiz-als-fenster", "en": "note-as-window"},
            "title": {"de": "Eine Notiz als Fenster öffnen", "en": "Opening a note as a window"},
            "lead": {
                "de": "Ein schwebendes Fenster bleibt über der App sichtbar, in der du gerade "
                      "arbeitest, und verschwindet nicht, wenn du woanders klickst.",
                "en": "A floating window stays visible above the app you are working in and does "
                      "not disappear when you click elsewhere.",
            },
            "body": {
                "de": [
                    ("img", "macos-floating-note.png",
                     "Ein schwebendes NoteBay-Notizfenster liegt über einem geöffneten Dokument"),
                    ("h", "Drei Wege dorthin"),
                    ("ul", [
                        "**Menüleiste:** Klick auf das NoteBay-Symbol, dann eine Notiz aus der "
                        "Liste wählen.",
                        "**Tastenkürzel:** `⌥⌘N` öffnet sofort ein neues schwebendes Fenster mit "
                        "einer leeren Notiz, auch wenn eine andere App im Vollbild läuft.",
                        "**Aus dem Hauptfenster:** die Notiz in der Liste mit der rechten Maustaste "
                        "anklicken und als Fenster öffnen.",
                    ]),
                    ("h", "Was in der Kopfleiste liegt"),
                    ("p", "Links schließt das Fenster. Daneben liegt „In Hauptapp öffnen“, das "
                          "dieselbe Notiz im großen Fenster zeigt. In der Mitte steht der Titel, "
                          "den du direkt bearbeiten kannst. Rechts führt das Menü mit drei Punkten "
                          "zu allem Weiteren: Favorit, Immer im Vordergrund, Transparenz, In Ordner "
                          "verschieben, Exportieren, Löschen, Einstellungen und Hilfe."),
                    ("note", "Das schwebende Fenster und das Hauptfenster zeigen dieselbe Notiz. "
                             "Was du hier tippst, steht dort sofort."),
                ],
                "en": [
                    ("img", "macos-floating-note.png",
                     "A floating NoteBay note window sitting above an open document"),
                    ("h", "Three ways in"),
                    ("ul", [
                        "**Menu bar:** click the NoteBay icon, then pick a note from the list.",
                        "**Keyboard:** `⌥⌘N` opens a new floating window with an empty note right "
                        "away, even when another app is running fullscreen.",
                        "**From the main window:** right-click the note in the list and open it as "
                        "a window.",
                    ]),
                    ("h", "What sits in the title bar"),
                    ("p", "On the left, close. Next to it, Open in main app, which shows the same "
                          "note in the big window. In the middle sits the title, which you can "
                          "edit directly. On the right, the three-dot menu holds everything else: "
                          "favourite, keep in front, transparency, move to folder, export, delete, "
                          "settings and help."),
                    ("note", "The floating window and the main window show the same note. What you "
                             "type in one is in the other immediately."),
                ],
            },
        },
        {
            "slug": {"de": "position-groesse-deckkraft", "en": "position-size-opacity"},
            "title": {"de": "Position, Größe, Deckkraft", "en": "Position, size, opacity"},
            "lead": {
                "de": "Jedes Fenster merkt sich, wo es stand und wie groß es war. Die Deckkraft "
                      "stellst du für alle schwebenden Fenster gemeinsam ein.",
                "en": "Every window remembers where it was and how big. Opacity is set once for "
                      "all floating windows.",
            },
            "body": {
                "de": [
                    ("h", "Verschieben und in Größe ändern"),
                    ("p", "Wie bei jedem Fenster: an der Kopfleiste ziehen, an den Kanten "
                          "vergrößern. Beim nächsten Öffnen derselben Notiz steht das Fenster "
                          "wieder da, wo du es zuletzt hattest."),
                    ("h", "Deckkraft"),
                    ("p", "Im Menü mit den drei Punkten liegt „Transparenz“, Tastenkürzel `⌥⌘T`. "
                          "Der Regler geht von 55 bis 100 Prozent und gilt für alle schwebenden "
                          "Fenster. Das Hauptfenster bleibt immer deckend."),
                    ("note", "Ist in den macOS-Bedienungshilfen „Transparenz reduzieren“ aktiv, "
                             "zeichnet NoteBay die Fenster deckend. Das ist Absicht: die "
                             "System-Einstellung hat Vorrang."),
                    ("h", "Immer im Vordergrund"),
                    ("p", "Standardmäßig liegt ein schwebendes Fenster über der App, in der du "
                          "arbeitest. Wenn es auch über allem anderen bleiben soll, schaltest du "
                          "im Menü „Immer im Vordergrund“ ein."),
                ],
                "en": [
                    ("h", "Moving and resizing"),
                    ("p", "Like any window: drag the title bar, resize at the edges. The next time "
                          "you open the same note, the window is back where you left it."),
                    ("h", "Opacity"),
                    ("p", "The three-dot menu has Transparency, shortcut `⌥⌘T`. The slider runs "
                          "from 55 to 100 per cent and applies to every floating window. The main "
                          "window is always opaque."),
                    ("note", "If Reduce transparency is on in macOS Accessibility settings, "
                             "NoteBay draws its windows opaque. That is deliberate: the system "
                             "setting wins."),
                    ("h", "Keep in front"),
                    ("p", "By default a floating window sits above the app you are working in. If "
                          "you want it above everything, turn on Keep in front in the menu."),
                ],
            },
        },
        {
            "slug": {"de": "tippen-ohne-fokusverlust", "en": "typing-without-losing-focus"},
            "title": {"de": "Tippen ohne Fokusverlust", "en": "Typing without losing focus"},
            "lead": {
                "de": "Das schwebende Fenster nimmt deinen Text an und gibt den Fokus sofort "
                      "zurück an die App darunter.",
                "en": "The floating window takes your text and hands focus straight back to the "
                      "app underneath.",
            },
            "body": {
                "de": [
                    ("p", "Das ist der Punkt, an dem sich ein Notizfenster von einem normalen "
                          "Fenster unterscheidet. Klickst du hinein und tippst, landet der Text in "
                          "der Notiz. Klickst du zurück in dein Dokument, steht der Cursor dort, wo "
                          "er war. Die App darunter verliert ihre Auswahl nicht, nur weil daneben "
                          "eine Notiz liegt."),
                    ("h", "Was das im Alltag heißt"),
                    ("ul", [
                        "Ein Telefonat mitschreiben, während im Browser das Kundenkonto offen "
                        "bleibt.",
                        "Eine Checkliste abhaken, ohne die Anwendung zu wechseln, in der du "
                        "gerade arbeitest.",
                        "Eine Zahl aus einer Tabelle notieren und in derselben Zelle weiterrechnen.",
                    ]),
                    ("note", "Weil das Fenster den Tastaturfokus bewusst nicht festhält, musst du "
                             "einmal hineinklicken, bevor du tippst. Ein Tastendruck von außen "
                             "landet nicht im Notizfenster."),
                ],
                "en": [
                    ("p", "This is where a note window differs from an ordinary one. Click into it "
                          "and type, and the text lands in the note. Click back into your document "
                          "and the cursor is where you left it. The app underneath does not lose "
                          "its selection just because a note sits next to it."),
                    ("h", "What that means day to day"),
                    ("ul", [
                        "Take notes during a call while the customer record stays open in the "
                        "browser.",
                        "Tick off a checklist without switching away from the app you are in.",
                        "Jot down a figure from a spreadsheet and keep working in the same cell.",
                    ]),
                    ("note", "Because the window deliberately does not hold the keyboard focus, "
                             "you click into it once before typing. A keystroke from outside will "
                             "not land in the note window."),
                ],
            },
        },
        {
            "slug": {"de": "mehrere-fenster", "en": "multiple-windows"},
            "title": {"de": "Mehrere Fenster gleichzeitig", "en": "Several windows at once"},
            "lead": {
                "de": "Du kannst so viele Notizen als Fenster offen halten, wie du willst. Jedes "
                      "ist eigenständig.",
                "en": "You can keep as many notes open as windows as you like. Each one is "
                      "independent.",
            },
            "body": {
                "de": [
                    ("p", "Jede Notiz bekommt höchstens ein Fenster. Öffnest du dieselbe Notiz "
                          "erneut, kommt das vorhandene Fenster nach vorn statt ein zweites "
                          "aufzugehen. Verschiedene Notizen liegen unabhängig nebeneinander, mit "
                          "eigener Position und Größe."),
                    ("h", "Ordnen nach Farbe"),
                    ("p", "Ein schwebendes Fenster trägt die Farbe seiner Notiz. Bei drei oder vier "
                          "offenen Fenstern erkennst du am Ton, welches welches ist, ohne den Titel "
                          "zu lesen. Wie du Farben vergibst, steht unter "
                          "[Notizfarben](../ordnen/notizfarben.html)."),
                    ("h", "Alle schließen"),
                    ("p", "Jedes Fenster schließt links in der Kopfleiste oder mit `⌘W`. "
                          "Geschlossene Fenster löschen nichts; die Notiz bleibt in der "
                          "Bibliothek."),
                ],
                "en": [
                    ("p", "Each note gets at most one window. Open the same note again and the "
                          "existing window comes forward instead of a second one appearing. "
                          "Different notes sit side by side independently, each with its own "
                          "position and size."),
                    ("h", "Telling them apart by colour"),
                    ("p", "A floating window carries the colour of its note. With three or four "
                          "windows open you can tell which is which by the tint, without reading "
                          "the title. Assigning colours is covered under "
                          "[Note colours](../organising/note-colours.html)."),
                    ("h", "Closing them"),
                    ("p", "Each window closes at the left of its title bar or with `⌘W`. Closing a "
                          "window deletes nothing; the note stays in the library."),
                ],
            },
        },
    ],
}
