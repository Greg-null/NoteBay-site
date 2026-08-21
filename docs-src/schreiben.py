"""Bereich „Schreiben". ACHTUNG: Es gibt KEIN `##`-Kürzel und KEINE Highlight-Farben —
siehe plan/store/funktionsfakten.md."""

BEREICH = {
    "slug": {"de": "schreiben", "en": "writing"},
    "title": {"de": "Schreiben", "en": "Writing"},
    "pages": [
        {
            "slug": {"de": "bloecke-und-slash-menue", "en": "blocks-and-slash-menu"},
            "title": {"de": "Blöcke und das Slash-Menü", "en": "Blocks and the slash menu"},
            "lead": {
                "de": "Eine Notiz besteht aus Blöcken. Ein `/` am Zeilenanfang öffnet das Menü, "
                      "aus dem du wählst, was die Zeile werden soll.",
                "en": "A note is made of blocks. A `/` at the start of a line opens the menu you "
                      "pick the block type from.",
            },
            "body": {
                "de": [
                    ("img", "macos-editor.png",
                     "Der NoteBay-Editor mit Überschrift, Absatz und einer Checkliste"),
                    ("h", "Die Blockarten"),
                    ("p", "Absatz, Überschrift in drei Ebenen, Aufzählung, nummerierte Liste, "
                          "Checkliste, Zitat, Code, Trennlinie, Bild und Tabelle. Enter beginnt "
                          "einen neuen Block, Backspace am Zeilenanfang führt den Block mit dem "
                          "vorigen zusammen."),
                    ("h", "Das Slash-Menü"),
                    ("p", "Tippe `/` am Zeilenanfang. Das Menü öffnet sich beim Cursor, auch wenn "
                          "in der Zeile schon Text steht: der Text bleibt, nur die Blockart "
                          "wechselt. Weitertippen filtert die Liste. Die Suche ist tolerant, „ueb“, "
                          "„üb“ und „ub“ finden alle die Überschriften."),
                    ("note", "Die Auswahl im Slash-Menü erfolgt derzeit per Klick. Pfeiltasten und "
                             "Enter sind in Arbeit."),
                    ("h", "Kürzel, wenn du sie kennst"),
                    ("p", "Am Anfang eines Absatzes wandeln diese Eingaben die Zeile sofort um:"),
                    ("kbd", [
                        ("- ", "Aufzählung"),
                        ("1. ", "nummerierte Liste"),
                        ("[] ", "Checkliste"),
                        ("> ", "Zitat"),
                        ("```", "Codeblock"),
                        ("---", "Trennlinie, beim Zeilenumbruch"),
                    ]),
                    ("note", "Für Überschriften gibt es bewusst kein `#`-Kürzel. Überschriften "
                             "kommen aus dem Slash-Menü, damit `#` im Text ein `#` bleibt."),
                ],
                "en": [
                    ("img", "macos-editor.png",
                     "The NoteBay editor with a heading, a paragraph and a checklist"),
                    ("h", "The block types"),
                    ("p", "Paragraph, heading in three levels, bullet list, numbered list, "
                          "checklist, quote, code, divider, image and table. Enter starts a new "
                          "block; backspace at the start of a line merges it into the one above."),
                    ("h", "The slash menu"),
                    ("p", "Type `/` at the start of a line. The menu opens at the cursor, even if "
                          "the line already has text: the text stays, only the block type changes. "
                          "Keep typing to filter. The search is forgiving, so \"ueb\", \"üb\" and "
                          "\"ub\" all find the headings."),
                    ("note", "Picking an entry in the slash menu is currently done by clicking. "
                             "Arrow keys and Enter are being worked on."),
                    ("h", "Shortcuts, once you know them"),
                    ("p", "At the start of a paragraph these turn the line straight away:"),
                    ("kbd", [
                        ("- ", "bullet list"),
                        ("1. ", "numbered list"),
                        ("[] ", "checklist"),
                        ("> ", "quote"),
                        ("```", "code block"),
                        ("---", "divider, on the line break"),
                    ]),
                    ("note", "There is deliberately no `#` shortcut for headings. Headings come "
                             "from the slash menu, so that a `#` in your text stays a `#`."),
                ],
            },
        },
        {
            "slug": {"de": "ueberschriften-listen-aufgaben", "en": "headings-lists-tasks"},
            "title": {"de": "Überschriften, Listen, Aufgaben", "en": "Headings, lists, tasks"},
            "lead": {
                "de": "Drei Überschriftebenen, zwei Listenarten und eine Checkliste mit "
                      "anklickbaren Kästchen.",
                "en": "Three heading levels, two kinds of list, and a checklist with boxes you "
                      "can tick.",
            },
            "body": {
                "de": [
                    ("h", "Überschriften"),
                    ("p", "Drei Ebenen, aus dem Slash-Menü als „Überschrift 1“ bis "
                          "„Überschrift 3“. Sie strukturieren lange Notizen und tauchen im Export "
                          "als `#`, `##` und `###` auf."),
                    ("h", "Listen"),
                    ("p", "Aufzählung und nummerierte Liste. Die Nummern zählt NoteBay selbst, du "
                          "tippst sie nicht mit. Mit der Tabulatortaste rückst du einen Punkt ein "
                          "und wieder aus."),
                    ("h", "Checklisten"),
                    ("p", "Eine Checkliste ist eine Liste mit Kästchen. Ein Klick setzt und "
                          "entfernt das Häkchen. Erledigte Punkte bleiben stehen, damit du siehst, "
                          "was du geschafft hast."),
                    ("note", "Aufgaben mit Datum und Erinnerungen gibt es bewusst nicht. Eine "
                             "Checkliste ist eine Liste, kein Kalender."),
                ],
                "en": [
                    ("h", "Headings"),
                    ("p", "Three levels, from the slash menu as Heading 1 to Heading 3. They give "
                          "long notes some structure and show up in the export as `#`, `##` and "
                          "`###`."),
                    ("h", "Lists"),
                    ("p", "Bullet and numbered. NoteBay does the numbering, you do not type it. "
                          "Tab indents an item and shift-tab moves it back out."),
                    ("h", "Checklists"),
                    ("p", "A checklist is a list with boxes. One click ticks and unticks. Finished "
                          "items stay where they are, so you can see what you got done."),
                    ("note", "Dated tasks and reminders are deliberately not part of this. A "
                             "checklist is a list, not a calendar."),
                ],
            },
        },
        {
            "slug": {"de": "tabellen", "en": "tables"},
            "title": {"de": "Tabellen", "en": "Tables"},
            "lead": {
                "de": "Eine Tabelle ist ein Block wie jeder andere. Zellen tragen Text, die "
                      "Kopfzeile ist fett.",
                "en": "A table is a block like any other. Cells hold text, and the header row is "
                      "bold.",
            },
            "body": {
                "de": [
                    ("h", "Anlegen und füllen"),
                    ("p", "Über das Slash-Menü, Eintrag „Tabelle“. Mit der Tabulatortaste wanderst "
                          "du von Zelle zu Zelle, mit den Pfeiltasten in alle Richtungen. Am Ende "
                          "der letzten Zeile legt Tab eine neue Zeile an."),
                    ("h", "Zeilen und Spalten"),
                    ("p", "Die Werkzeugleiste über der Tabelle fügt Zeilen und Spalten ein und "
                          "entfernt sie. Eine Auswahl über mehrere Zellen lässt sich gemeinsam "
                          "fett setzen oder leeren."),
                    ("h", "Kopfzeile"),
                    ("p", "Ohne eigenes Zutun ist die erste Zeile fett. Sobald du Fett selbst "
                          "setzt, gilt deine Entscheidung für die ganze Tabelle."),
                    ("note", "Beim Export nach Markdown bleiben Inhalt und Struktur erhalten, die "
                             "Spaltenbreiten nicht. Markdown kennt keine Breiten."),
                ],
                "en": [
                    ("h", "Creating and filling"),
                    ("p", "From the slash menu, entry Table. Tab moves you cell by cell, the arrow "
                          "keys move in every direction. At the end of the last row, tab adds a new "
                          "one."),
                    ("h", "Rows and columns"),
                    ("p", "The toolbar above the table inserts and removes rows and columns. A "
                          "selection across several cells can be bolded or cleared in one go."),
                    ("h", "The header row"),
                    ("p", "Left alone, the first row is bold. As soon as you set bold yourself, "
                          "your choice applies to the whole table."),
                    ("note", "Exporting to Markdown keeps content and structure but not column "
                             "widths. Markdown has no notion of width."),
                ],
            },
        },
        {
            "slug": {"de": "bilder", "en": "images"},
            "title": {"de": "Bilder einfügen und skalieren", "en": "Adding and resizing images"},
            "lead": {
                "de": "Bilder liegen als Anhang bei der Notiz und lassen sich in der Breite "
                      "ziehen.",
                "en": "Images are stored as attachments alongside the note, and you can drag them "
                      "wider or narrower.",
            },
            "body": {
                "de": [
                    ("h", "Einfügen"),
                    ("p", "Über das Slash-Menü, Eintrag „Bild“, oder per Ziehen aus dem Finder in "
                          "die Notiz. Ein Klick auf einen leeren Bildblock öffnet den Dateidialog "
                          "erneut."),
                    ("h", "Größe"),
                    ("p", "An den Kanten ziehen. Die Breite wird bei der Notiz gespeichert und "
                          "gilt auf beiden Geräten. Schmaler als 64 Punkt wird ein Bild nicht."),
                    ("h", "Größenordnungen"),
                    ("p", "Ab 25 MB warnt NoteBay, weil große Anhänge die Synchronisierung "
                          "spürbar verlängern und gegen dein iCloud-Kontingent zählen. Über 100 MB "
                          "je Anhang lehnt NoteBay ab."),
                    ("note", "Beim Export liegen die Anhänge als Dateien neben den "
                             "Markdown-Dateien, mit relativen Verweisen."),
                ],
                "en": [
                    ("h", "Adding"),
                    ("p", "From the slash menu, entry Image, or by dragging a file from Finder into "
                          "the note. Clicking an empty image block opens the file dialog again."),
                    ("h", "Size"),
                    ("p", "Drag the edges. The width is stored with the note and applies on both "
                          "devices. An image will not go narrower than 64 points."),
                    ("h", "How large is too large"),
                    ("p", "From 25 MB NoteBay warns you, because big attachments noticeably slow "
                          "syncing and count against your iCloud storage. Above 100 MB per "
                          "attachment it declines."),
                    ("note", "On export the attachments sit as files next to the Markdown files, "
                             "with relative links."),
                ],
            },
        },
        {
            "slug": {"de": "codebloecke", "en": "code-blocks"},
            "title": {"de": "Codeblöcke", "en": "Code blocks"},
            "lead": {
                "de": "Ein Codeblock hält Text in fester Schrittweite, ohne dass etwas "
                      "umformatiert wird.",
                "en": "A code block keeps text in a monospaced font and leaves it alone.",
            },
            "body": {
                "de": [
                    ("h", "Anlegen"),
                    ("p", "Drei Backticks in eine leere Zeile tippen, oder das Slash-Menü, Eintrag "
                          "„Code“. Innerhalb des Blocks beginnt Enter eine neue Zeile statt einen "
                          "neuen Block."),
                    ("h", "Wieder heraus"),
                    ("p", "Ist der Codeblock der letzte Block der Notiz, legt NoteBay darunter "
                          "einen leeren Absatz an, damit du ihn nach unten verlassen kannst. "
                          "Backspace am Anfang eines leeren Codeblocks löscht ihn."),
                    ("note", "Automatisches Einrücken oder Formatieren von Quellcode gibt es "
                             "nicht. Der Block gibt zurück, was du hineinschreibst."),
                ],
                "en": [
                    ("h", "Creating one"),
                    ("p", "Type three backticks on an empty line, or use the slash menu, entry "
                          "Code. Inside the block, Enter starts a new line rather than a new "
                          "block."),
                    ("h", "Getting back out"),
                    ("p", "If the code block is the last block in the note, NoteBay adds an empty "
                          "paragraph below it so you can leave downwards. Backspace at the start "
                          "of an empty code block removes it."),
                    ("note", "There is no automatic indenting or source formatting. The block "
                             "gives back what you put in."),
                ],
            },
        },
        {
            "slug": {"de": "text-auszeichnen", "en": "text-formatting"},
            "title": {"de": "Text auszeichnen", "en": "Formatting text"},
            "lead": {
                "de": "Fett, kursiv, durchgestrichen und Inline-Code. Bewusst vier, nicht vierzig.",
                "en": "Bold, italic, strikethrough and inline code. Four, deliberately, not "
                      "forty.",
            },
            "body": {
                "de": [
                    ("kbd", [
                        ("⌘B", "fett"),
                        ("⌘I", "kursiv"),
                        ("⌘⇧X", "durchgestrichen"),
                        ("⌘⇧V", "einsetzen und Stil anpassen"),
                    ]),
                    ("p", "Inline-Code setzt du über das Menü Format. Alle vier findest du auch in "
                          "der Formatleiste, die bei einer Textauswahl erscheint."),
                    ("h", "Warum es keine Textfarben gibt"),
                    ("p", "Schriftgröße, Schriftfarbe und Schriftart als Inhaltsformatierung sind "
                          "kein Ziel dieser App. Eine Notiz soll auf beiden Geräten und im Export "
                          "gleich aussehen, und das hält sie lesbar. Farbe gibt es dort, wo sie "
                          "beim Wiederfinden hilft: als Farbe der ganzen Notiz."),
                    ("note", "Die globale Standard-Textgröße und der Zeilenabstand sind "
                             "Darstellungseinstellungen unter Einstellungen, Darstellung. Sie "
                             "ändern die Anzeige, nicht den Inhalt."),
                ],
                "en": [
                    ("kbd", [
                        ("⌘B", "bold"),
                        ("⌘I", "italic"),
                        ("⌘⇧X", "strikethrough"),
                        ("⌘⇧V", "paste and match style"),
                    ]),
                    ("p", "Inline code sits in the Format menu. All four are also in the format "
                          "bar that appears when you select text."),
                    ("h", "Why there are no text colours"),
                    ("p", "Font size, colour and typeface as content formatting are not a goal of "
                          "this app. A note should look the same on both devices and in the "
                          "export, and that keeps it readable. Colour lives where it helps you "
                          "find things again: as the colour of the whole note."),
                    ("note", "The global default text size and line spacing are display settings, "
                             "under Settings, Appearance. They change how it looks, not what it "
                             "is."),
                ],
            },
        },
    ],
}
