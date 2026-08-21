"""Bereich „KI freigeben (MCP)"."""

WERKZEUGE_KOPF = {
    "de": ["Werkzeug", "Zweck"],
    "en": ["Tool", "Purpose"],
}
WERKZEUGE = {
    "de": [
        ["list_folders", "Freigegebene Ordner und Unterordner listen"],
        ["create_folder", "Unterordner unter einem freigegebenen Ordner anlegen"],
        ["rename_folder", "Ordner umbenennen"],
        ["move_folder", "Ordner verschieben; Quelle und Ziel müssen freigegeben sein"],
        ["archive_folder", "Ordner samt Inhalt archivieren"],
        ["unarchive_folder", "Archivierung aufheben"],
        ["list_notes", "Notizen eines Ordners, ohne Papierkorb"],
        ["read_note", "Notiz als Markdown lesen"],
        ["search_notes", "Volltextsuche über die freigegebenen Notizen"],
        ["create_note", "Notiz in einem freigegebenen Ordner anlegen"],
        ["update_note", "Notizinhalt vollständig aus Markdown ersetzen"],
        ["rename_note", "Titel ändern"],
        ["move_note", "Notiz in einen anderen freigegebenen Ordner verschieben"],
        ["duplicate_note", "Notiz im selben Ordner duplizieren"],
        ["archive_note", "Notiz archivieren"],
        ["unarchive_note", "Archivierung aufheben"],
    ],
    "en": [
        ["list_folders", "List unlocked folders and their subfolders"],
        ["create_folder", "Create a subfolder under an unlocked folder"],
        ["rename_folder", "Rename a folder"],
        ["move_folder", "Move a folder; source and target must both be unlocked"],
        ["archive_folder", "Archive a folder with its contents"],
        ["unarchive_folder", "Take a folder out of the archive"],
        ["list_notes", "Notes of a folder, excluding the trash"],
        ["read_note", "Read a note as Markdown"],
        ["search_notes", "Full text search across the unlocked notes"],
        ["create_note", "Create a note in an unlocked folder"],
        ["update_note", "Replace a note's content entirely from Markdown"],
        ["rename_note", "Change the title"],
        ["move_note", "Move a note into another unlocked folder"],
        ["duplicate_note", "Duplicate a note in the same folder"],
        ["archive_note", "Archive a note"],
        ["unarchive_note", "Take a note out of the archive"],
    ],
}

SNIPPET = """{
  "mcpServers": {
    "notebay": {
      "type": "http",
      "url": "http://127.0.0.1:27431/mcp",
      "headers": {
        "Authorization": "Bearer <DEIN-TOKEN>"
      }
    }
  }
}"""

BEREICH = {
    "slug": {"de": "ki-freigeben", "en": "ai-access"},
    "title": {"de": "KI freigeben (MCP)", "en": "AI access (MCP)"},
    "pages": [
        {
            "slug": {"de": "was-mcp-ist", "en": "what-mcp-is"},
            "title": {"de": "Was MCP ist", "en": "What MCP is"},
            "lead": {
                "de": "Eine Schnittstelle, über die ein KI-Assistent in deiner Notizbibliothek "
                      "arbeiten kann. Auf deinem Rechner, nicht in der Cloud.",
                "en": "An interface an AI assistant can use to work inside your note library. On "
                      "your machine, not in the cloud.",
            },
            "body": {
                "de": [
                    ("p", "NoteBay bringt einen kleinen Server mit, der nur auf deinem Mac "
                          "erreichbar ist. Assistenten wie Claude verbinden sich damit und können "
                          "Notizen lesen, anlegen, umbenennen und sortieren. Was sie dabei sehen, "
                          "entscheidest du pro Ordner."),
                    ("h", "Wofür sich das lohnt"),
                    ("ul", [
                        "„Fass die Meeting-Notizen dieser Woche zu einer Übersicht zusammen.“",
                        "„Leg für jedes offene Thema aus dem Protokoll eine eigene Notiz an.“",
                        "„Räum den Ordner Projekte auf und benenne die Notizen einheitlich.“",
                        "„Such alles zur API-Migration und stell mir einen Statusbericht "
                        "zusammen.“",
                    ]),
                    ("h", "Drei Stufen"),
                    ("p", "Unter Einstellungen, KI-Zugriff wählst du zwischen „Aus“ (der Server "
                          "läuft nicht), „Nur Lesen“ (alle Schreib-Werkzeuge verweigern) und "
                          "„Lesen + Schreiben“. Ab Werk ist der Zugriff aus."),
                    ("note", "Ohne laufende NoteBay-App gibt es keinen Zugriff. Der Server ist "
                             "Teil der Mac-App, nicht ein Dienst irgendwo."),
                ],
                "en": [
                    ("p", "NoteBay ships a small server that is only reachable on your own Mac. "
                          "Assistants like Claude connect to it and can read, create, rename and "
                          "sort notes. What they see is your decision, folder by folder."),
                    ("h", "What it is good for"),
                    ("ul", [
                        "\"Summarise this week's meeting notes into one overview.\"",
                        "\"Create a note for every open item in the minutes.\"",
                        "\"Tidy up the Projects folder and give the notes consistent names.\"",
                        "\"Find everything about the API migration and write me a status "
                        "report.\"",
                    ]),
                    ("h", "Three levels"),
                    ("p", "Under Settings, AI access you choose between Off (the server does not "
                          "run), Read only (every write tool refuses) and Read and write. Out of "
                          "the box, access is off."),
                    ("note", "Without NoteBay running there is no access. The server is part of "
                             "the Mac app, not a service somewhere."),
                ],
            },
        },
        {
            "slug": {"de": "ordner-freigeben", "en": "unlock-a-folder"},
            "title": {"de": "Einen Ordner freigeben", "en": "Unlocking a folder"},
            "lead": {
                "de": "Freigaben gelten pro Ordner. Alles ist gesperrt, bis du es einzeln "
                      "freigibst.",
                "en": "Unlocking works per folder. Everything is blocked until you unlock it "
                      "yourself.",
            },
            "body": {
                "de": [
                    ("img", "ios-folders.png",
                     "Ordnerliste auf dem iPhone; am Symbol ist zu sehen, ob die KI lesen darf"),
                    ("h", "So gibst du frei"),
                    ("p", "Rechtsklick auf den Ordner, dann „KI-Zugriff freigeben“. Zum "
                          "Zurücknehmen derselbe Weg, dort steht dann „KI-Zugriff blockieren“."),
                    ("h", "Was du am Symbol siehst"),
                    ("ul", [
                        "**Schloss:** gesperrt. Für eine KI existiert dieser Ordner nicht.",
                        "**Funkeln:** freigegeben. Eine KI darf lesen, und je nach Stufe auch "
                        "schreiben.",
                    ]),
                    ("note", "Unterordner erben nichts automatisch. Was du nicht ausdrücklich "
                             "freigegeben hast, bleibt gesperrt."),
                ],
                "en": [
                    ("img", "ios-folders.png",
                     "The folder list on the iPhone; the icon shows whether the AI may read"),
                    ("h", "How to unlock"),
                    ("p", "Right-click the folder, then Unlock AI access. To take it back, the "
                          "same route, where it now says Block AI access."),
                    ("h", "What the icon tells you"),
                    ("ul", [
                        "**Lock:** blocked. As far as an AI is concerned, this folder does not "
                        "exist.",
                        "**Sparkle:** unlocked. An AI may read it, and depending on the level "
                        "write to it.",
                    ]),
                    ("note", "Subfolders inherit nothing automatically. Anything you have not "
                             "explicitly unlocked stays blocked."),
                ],
            },
        },
        {
            "slug": {"de": "was-die-ki-sieht", "en": "what-the-ai-sees"},
            "title": {"de": "Was der Assistent sieht und was nicht",
                      "en": "What the assistant sees and what it does not"},
            "lead": {
                "de": "Nur freigegebene Ordner. Alles andere ist nicht bloß verborgen, es ist "
                      "nicht unterscheidbar von „gibt es nicht“.",
                "en": "Only unlocked folders. Everything else is not merely hidden, it is "
                      "indistinguishable from \"does not exist\".",
            },
            "body": {
                "de": [
                    ("h", "Was geschützt bleibt"),
                    ("ul", [
                        "Gesperrte Inhalte tauchen in keiner Liste, keiner Suche und keinem "
                        "Zähler auf. Selbst der Zugriff über eine bekannte ID liefert nur "
                        "`not_found`, denselben Code wie für etwas, das es nicht gibt.",
                        "Es gibt keine Lösch-Werkzeuge und keinen Zugriff auf den Papierkorb.",
                        "Vor jeder Änderung legt NoteBay einen Schnappschuss der Notiz an, 30 Tage "
                        "aufbewahrt und mit einem Klick wiederherstellbar.",
                        "Jede Operation steht im Audit-Log, 90 Tage lang, exportierbar als Text.",
                        "Der Server hört nur auf `127.0.0.1` und verlangt bei jeder Verbindung "
                        "das Pairing-Token.",
                    ]),
                    ("h", "Was eine KI nicht sieht"),
                    ("p", "Notizfarben, Favoriten-Sterne und die Deckkraft von Fenstern sind reine "
                          "Anzeige-Eigenschaften und über den MCP nicht sichtbar."),
                    ("note", "Wenn ein Assistent behauptet, eine Notiz existiere nicht, kann das "
                             "auch heißen: sie liegt in einem gesperrten Ordner. Das ist Absicht, "
                             "denn die Unterscheidung wäre selbst schon eine Auskunft."),
                ],
                "en": [
                    ("h", "What stays protected"),
                    ("ul", [
                        "Blocked content appears in no listing, no search and no count. Even "
                        "access by a known ID returns only `not_found`, the same code as for "
                        "something that does not exist.",
                        "There are no delete tools and no access to the trash.",
                        "Before any change NoteBay takes a snapshot of the note, kept for 30 days "
                        "and restorable in one click.",
                        "Every operation is written to the audit log, kept 90 days, exportable as "
                        "text.",
                        "The server listens on `127.0.0.1` only and demands the pairing token on "
                        "every connection.",
                    ]),
                    ("h", "What an AI does not see"),
                    ("p", "Note colours, favourite stars and window opacity are display properties "
                          "and are not visible over MCP."),
                    ("note", "If an assistant claims a note does not exist, it may also mean the "
                             "note sits in a blocked folder. That is deliberate, because telling "
                             "the two apart would itself be an answer."),
                ],
            },
        },
        {
            "slug": {"de": "einrichtung-claude", "en": "setup-with-claude"},
            "title": {"de": "Einrichtung mit Claude", "en": "Setting up with Claude"},
            "lead": {
                "de": "Token kopieren, Konfiguration einsetzen, Client neu starten.",
                "en": "Copy the token, paste the configuration, restart the client.",
            },
            "body": {
                "de": [
                    ("ol", [
                        "In NoteBay unter Einstellungen, KI-Zugriff die Stufe „Nur Lesen“ oder "
                        "„Lesen + Schreiben“ wählen.",
                        "Dort das Pairing-Token anzeigen und kopieren. Der Knopf „Konfiguration "
                        "kopieren“ liefert das Snippet gleich mit eingesetztem Token.",
                        "Das Snippet in die MCP-Konfiguration deines Clients einsetzen.",
                        "Client neu starten. Danach mindestens einen Ordner freigeben.",
                    ]),
                    ("code", SNIPPET),
                    ("h", "Wenn die Verbindung abgewiesen wird"),
                    ("ul", [
                        "Läuft NoteBay? Ohne App kein Server.",
                        "Steht die Stufe auf „Aus“?",
                        "Passt das Token noch? Nach „Token erneuern“ muss der Client aktualisiert "
                        "werden.",
                        "Ist der Port belegt? Er lässt sich in den Einstellungen ändern; dann "
                        "muss die URL im Client mitwandern.",
                    ]),
                    ("note", "Für Agenten gibt es ein fertiges Skill-Paket mit allen Werkzeugen, "
                             "Beispielaufrufen und den Markdown-Konventionen. Der Link steht auf "
                             "der [Startseite](~/index.html#mcp)."),
                ],
                "en": [
                    ("ol", [
                        "In NoteBay, under Settings, AI access, pick Read only or Read and write.",
                        "Show and copy the pairing token there. The Copy configuration button "
                        "hands you the snippet with the token already filled in.",
                        "Paste the snippet into your client's MCP configuration.",
                        "Restart the client. Then unlock at least one folder.",
                    ]),
                    ("code", SNIPPET.replace("<DEIN-TOKEN>", "<YOUR-TOKEN>")),
                    ("h", "If the connection is refused"),
                    ("ul", [
                        "Is NoteBay running? No app, no server.",
                        "Is the level set to Off?",
                        "Is the token still current? After Regenerate token the client needs "
                        "updating.",
                        "Is the port taken? You can change it in the settings, and then the URL "
                        "in the client has to follow.",
                    ]),
                    ("note", "For agents there is a ready-made skill package with every tool, "
                             "example calls and the Markdown conventions. The link is on the "
                             "[home page](~/index.html#mcp)."),
                ],
            },
        },
        {
            "slug": {"de": "werkzeuge", "en": "tools"},
            "title": {"de": "Die 16 Werkzeuge", "en": "The 16 tools"},
            "lead": {
                "de": "Was ein Assistent tun kann. Löschen ist nicht dabei, in keiner Form.",
                "en": "What an assistant can do. Deleting is not on the list, in any form.",
            },
            "body": {
                "de": [
                    ("table", WERKZEUGE_KOPF["de"], WERKZEUGE["de"]),
                    ("h", "Fehlercodes"),
                    ("ul", [
                        "`not_found` — gibt es im freigegebenen Bereich nicht, oder ist gesperrt.",
                        "`note_limit_reached` — die kostenlose Version ist bei 10 Notizen am Ende.",
                        "`read_only_mode` — ein Schreib-Werkzeug in der Stufe „Nur Lesen“.",
                        "`invalid_operation` — fachlich unzulässig, etwa ein Ordner in sich selbst.",
                        "`invalid_params` — fehlende oder falsch getippte Parameter.",
                    ]),
                    ("note", "`update_note` ersetzt den GANZEN Notizinhalt. Ein Assistent, der nur "
                             "einen Absatz ändern will, liest die Notiz zuerst und schickt sie "
                             "vollständig zurück."),
                ],
                "en": [
                    ("table", WERKZEUGE_KOPF["en"], WERKZEUGE["en"]),
                    ("h", "Error codes"),
                    ("ul", [
                        "`not_found` — does not exist in the unlocked area, or is blocked.",
                        "`note_limit_reached` — the free version stops at 10 notes.",
                        "`read_only_mode` — a write tool while the level is Read only.",
                        "`invalid_operation` — not allowed, such as moving a folder into itself.",
                        "`invalid_params` — missing or wrongly typed parameters.",
                    ]),
                    ("note", "`update_note` replaces the WHOLE note content. An assistant that "
                             "wants to change one paragraph reads the note first and sends it back "
                             "complete."),
                ],
            },
        },
    ],
}
