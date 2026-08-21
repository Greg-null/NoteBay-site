#!/usr/bin/env python3
"""Erzeugt den Dokumentations-Bereich der Website aus `docs-src/`.

    website/build-docs.py            # baut beide Sprachbäume
    website/build-docs.py --check    # baut nichts, prüft nur die Inhalte

Ergebnis: `website/docs/**` (deutsch) und `website/en/docs/**` (englisch), reines HTML plus
eine CSS-Datei, eine JS-Datei und ein Suchindex je Sprache. Kein Framework, keine Fremdbibliothek
(MIT-only-Regel), nichts, was zur Laufzeit nachgeladen wird außer dem Suchindex.

WARUM EIN GENERATOR UND NICHT ZWEI DUTZEND HANDGESCHRIEBENE SEITEN JE SPRACHE: Seitenleiste,
„Weiter"-Link und Suchindex hängen von der GESAMTEN Gliederung ab. Von Hand gepflegt wäre jede neue
Seite ein Eingriff an dreißig Stellen, und die beiden Sprachbäume wären nach der zweiten Änderung
auseinandergelaufen. Die Inhalte liegen deshalb je Bereich in EINER Datei, beide Sprachen
nebeneinander — wer etwas ändert, sieht sofort, ob die andere Sprache nachzieht.

INHALTLICHE QUELLE ist `plan/store/funktionsfakten.md` (am Code geprüft). NICHT DESIGN.md oder
ARCHITECTURE.md: dort sind Funktionen spezifiziert, die es im ausgelieferten Code nicht gibt — genau
daraus entstanden die drei falschen Versprechen, die am 21.08.2026 korrigiert wurden.
"""

import html
import importlib.util
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = os.path.join(HIER, "docs-src")
SPRACHEN = ("de", "en")

# Reihenfolge der Bereiche = Reihenfolge im Menü und der „Weiter"-Kette. Absicht: „Schwebende
# Fenster" steht vor „Schreiben", weil das der Grund ist, aus dem jemand die App installiert.
BEREICHE = ["start", "schwebend", "erfassen", "schreiben", "ordnen", "sync", "ki", "vollversion",
            "referenz"]

UI = {
    "de": {
        "docs": "Dokumentation", "home": "Startseite", "next": "Weiter",
        "search": "Dokumentation durchsuchen …", "no_hits": "Keine Treffer",
        "overview": "Übersicht",
        "overview_lead": "Jede Funktion von NoteBay, kurz erklärt und mit Bild. Wenn du neu bist, "
                         "fang oben an; sonst nimm die Suche.",
        "lang_switch": "EN", "lang_label": "Switch to the English documentation",
        "imprint": "Impressum", "privacy": "Datenschutz", "support": "Support",
        "faq_hint": "Etwas nicht gefunden?", "faq_link": "Häufige Fragen auf der Startseite",
    },
    "en": {
        "docs": "Documentation", "home": "Home", "next": "Next",
        "search": "Search the documentation …", "no_hits": "No matches",
        "overview": "Overview",
        "overview_lead": "Every NoteBay feature, briefly explained and with a picture. New here? "
                         "Start at the top. Otherwise use the search.",
        "lang_switch": "DE", "lang_label": "Zur deutschen Dokumentation wechseln",
        "imprint": "Impressum", "privacy": "Privacy", "support": "Support",
        "faq_hint": "Didn't find it?", "faq_link": "Frequently asked questions on the home page",
    },
}


def lade_bereiche():
    """Lädt `docs-src/<name>.py` und sammelt deren `BEREICH`-Wörterbuch in Menü-Reihenfolge."""
    bereiche = []
    for name in BEREICHE:
        pfad = os.path.join(QUELLE, f"{name}.py")
        if not os.path.exists(pfad):
            sys.exit(f"✗ Inhaltsdatei fehlt: {pfad}")
        spec = importlib.util.spec_from_file_location(f"docs_{name}", pfad)
        modul = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modul)
        bereiche.append(modul.BEREICH)
    return bereiche


# ---------------------------------------------------------------- Wege

def seiten_pfad(bereich, seite, lang):
    """Pfad der Seite RELATIV zur Sprachwurzel, z. B. `docs/schreiben/tabellen.html`."""
    return f"docs/{bereich['slug'][lang]}/{seite['slug'][lang]}.html"


def relativ(von, nach):
    """Relativer Link von einer Seite zu einer anderen, beide relativ zur Sprachwurzel."""
    return os.path.relpath(nach, os.path.dirname(von))


# ---------------------------------------------------------------- Inhaltsblöcke

def text_zu_html(text, wurzel=""):
    """In den Inhalten erlaubt: `**fett**`, `` `code` `` und `[Text](ziel)`. Alles andere wird
    maskiert — die Inhaltsdateien sollen kein rohes HTML enthalten müssen.

    Ein Linkziel darf mit `~/` beginnen und meint dann die WURZEL der Website. Handgeschriebene
    `../../`-Ketten wären in den Inhalten falsch, weil die englischen Seiten unter `/en/` eine
    Ebene tiefer liegen als die deutschen — genau daran hingen am 21.08. sechs tote Verweise."""
    out = html.escape(text, quote=False)
    out = re.sub(r"\[([^\]]+)\]\(~/([^)]*)\)", rf'<a href="{wurzel}\2">\1</a>', out)
    out = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    return out


def block_zu_html(block, bild_praefix, wurzel=""):
    art = block[0]
    if art == "p":
        return f"<p>{text_zu_html(block[1], wurzel)}</p>"
    if art == "h":
        anker = re.sub(r"[^a-z0-9]+", "-", block[1].lower()).strip("-")
        return f'<h2 id="{anker}">{text_zu_html(block[1], wurzel)}</h2>'
    if art in ("ul", "ol"):
        punkte = "".join(f"<li>{text_zu_html(p, wurzel)}</li>" for p in block[1])
        return f"<{art}>{punkte}</{art}>"
    if art == "code":
        return f"<pre><code>{html.escape(block[1])}</code></pre>"
    if art == "note":
        return f'<aside class="note">{text_zu_html(block[1], wurzel)}</aside>'
    if art == "img":
        datei, alt = block[1], block[2]
        klasse = "shot shot-phone" if datei.startswith("ios-") else "shot"
        return (f'<figure><img class="{klasse}" src="{bild_praefix}{datei}" '
                f'alt="{html.escape(alt, quote=True)}" loading="lazy"></figure>')
    if art == "kbd":
        zeilen = "".join(f"<tr><td><kbd>{html.escape(k)}</kbd></td><td>{text_zu_html(v, wurzel)}</td></tr>"
                         for k, v in block[1])
        return ('<div class="table-scroll"><table class="kbd-table"><tbody>'
                f"{zeilen}</tbody></table></div>")
    if art == "table":
        kopf, zeilen = block[1], block[2]
        th = "".join(f"<th>{text_zu_html(z)}</th>" for z in kopf)
        tr = "".join("<tr>" + "".join(f"<td>{text_zu_html(z)}</td>" for z in r) + "</tr>"
                     for r in zeilen)
        return (f'<div class="table-scroll"><table><thead><tr>{th}</tr></thead>'
                f"<tbody>{tr}</tbody></table></div>")
    sys.exit(f"✗ Unbekannte Blockart: {art}")


def nur_text(bloecke, lead):
    """Fließtext einer Seite für den Suchindex, ohne Markup und ohne Bild-Alternativtexte."""
    teile = [lead]
    for block in bloecke:
        if block[0] in ("p", "h", "note"):
            teile.append(block[1])
        elif block[0] in ("ul", "ol"):
            teile.extend(block[1])
        elif block[0] == "kbd":
            teile.extend(f"{k} {v}" for k, v in block[1])
        elif block[0] == "table":
            teile.extend(block[1])
            for zeile in block[2]:
                teile.extend(zeile)
    return re.sub(r"[`*\[\]()]|https?://\S+", " ", " ".join(teile))


# ---------------------------------------------------------------- Gerüst

def seitenleiste(bereiche, lang, aktuell_pfad):
    teile = ['<nav class="docs-nav" aria-label="Dokumentation">']
    uebersicht = "docs/index.html"
    aktiv = ' class="active"' if aktuell_pfad == uebersicht else ""
    teile.append(f'<a{aktiv} href="{relativ(aktuell_pfad, uebersicht)}">'
                 f'{UI[lang]["overview"]}</a>')
    for bereich in bereiche:
        teile.append(f'<p class="docs-nav-title">{html.escape(bereich["title"][lang])}</p>')
        for seite in bereich["pages"]:
            ziel = seiten_pfad(bereich, seite, lang)
            aktiv = ' class="active"' if ziel == aktuell_pfad else ""
            teile.append(f'<a{aktiv} href="{relativ(aktuell_pfad, ziel)}">'
                         f'{html.escape(seite["title"][lang])}</a>')
    teile.append("</nav>")
    return "\n".join(teile)


GERUEST = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — NoteBay</title>
<meta name="description" content="{description}">
<link rel="alternate" hreflang="de" href="https://notebay.app/{alt_de}">
<link rel="alternate" hreflang="en" href="https://notebay.app/{alt_en}">
<link rel="icon" href='data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="%230A66D0"/><path d="M18 46V18h6l16 20V18h6v28h-6L24 26v20z" fill="white"/></svg>'>
<link rel="stylesheet" href="{css}">
</head>
<body>

<header class="site">
  <div class="wrap site-row">
    <a class="brand" href="{home}" aria-label="NoteBay">
      <svg width="26" height="26" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#0A66D0"/><path d="M18 46V18h6l16 20V18h6v28h-6L24 26v20z" fill="white"/></svg>
      NoteBay
    </a>
    <nav class="main" aria-label="{docs}">
      <a href="{home}">{home_label}</a>
      <a href="{docs_index}">{docs}</a>
    </nav>
    <a class="lang" href="{lang_href}" hreflang="{lang_other}" lang="{lang_other}" aria-label="{lang_label}">{lang_switch}</a>
  </div>
</header>

<div class="wrap docs-layout">
  <aside class="docs-side">
    <form class="docs-search" role="search" onsubmit="return false">
      <input type="search" id="docs-q" data-index="{index}" data-empty="{no_hits}"
             placeholder="{search}" aria-label="{search}" autocomplete="off">
      <ul id="docs-results" class="docs-results" hidden></ul>
    </form>
{sidebar}
  </aside>

  <main class="docs-main">
{content}
  </main>
</div>

<footer class="site">
  <div class="wrap foot-grid">
    <div><strong style="color:var(--ink)">NoteBay</strong><br>© 2026 Gregory Reinke</div>
    <div class="foot-links">
      <a href="{imprint_href}">{imprint}</a>
      <a href="{privacy_href}">{privacy}</a>
      <a href="mailto:reinke.support@gmail.com">{support}: reinke.support@gmail.com</a>
    </div>
  </div>
</footer>
<script src="{js}" defer></script>
</body>
</html>
"""


def baue_seite(bereiche, lang, pfad, titel, beschreibung, inhalt_html, gegenstueck):
    """Setzt eine Seite ins Gerüst. `pfad` ist relativ zur Sprachwurzel."""
    tiefe = pfad.count("/")
    # Die englischen Seiten liegen eine Ebene tiefer, unter /en/.
    zur_site_wurzel = "../" * (tiefe + (1 if lang == "en" else 0))
    zur_sprachwurzel = "../" * tiefe
    ui = UI[lang]
    return GERUEST.format(
        lang=lang,
        title=html.escape(titel, quote=True),
        description=html.escape(beschreibung, quote=True),
        alt_de=gegenstueck["de"], alt_en=gegenstueck["en"],
        css=f"{zur_sprachwurzel}docs/docs.css",
        js=f"{zur_sprachwurzel}docs/docs.js",
        index=f"{zur_sprachwurzel}docs/search-index.json",
        no_hits=html.escape(ui["no_hits"], quote=True),
        search=html.escape(ui["search"], quote=True),
        home=f"{zur_sprachwurzel}index.html",
        home_label=ui["home"],
        docs=ui["docs"],
        docs_index=f"{zur_sprachwurzel}docs/index.html",
        # Die Gegenseite hat EIGENE Slugs (`ordnen` vs. `organising`) — den Pfad daher aus
        # `gegenstueck` nehmen, nicht aus dem eigenen `pfad`.
        lang_href=zur_site_wurzel + gegenstueck["en" if lang == "de" else "de"],
        lang_other=("en" if lang == "de" else "de"),
        lang_switch=ui["lang_switch"], lang_label=ui["lang_label"],
        imprint_href=f"{zur_site_wurzel}legal/impressum.html", imprint=ui["imprint"],
        privacy_href=f"{zur_site_wurzel}legal/privacy.html", privacy=ui["privacy"],
        support=ui["support"],
        sidebar=seitenleiste(bereiche, lang, pfad),
        content=inhalt_html,
    )


# ---------------------------------------------------------------- Bau

def baue(bereiche, schreiben=True):
    fehler = []
    dateien = 0
    for lang in SPRACHEN:
        wurzel = HIER if lang == "de" else os.path.join(HIER, "en")
        # Von `docs/<bereich>/<seite>.html` sind es zwei Ebenen zur Sprachwurzel; die englischen
        # Seiten liegen zusätzlich unter `/en/`, also eine Ebene tiefer zur Website-Wurzel.
        zur_wurzel = "../" * (2 + (1 if lang == "en" else 0))
        bild_praefix = zur_wurzel + f"assets/{lang}/"
        kette = [(b, s) for b in bereiche for s in b["pages"]]
        index = []

        for pos, (bereich, seite) in enumerate(kette):
            pfad = seiten_pfad(bereich, seite, lang)
            lead = seite["lead"][lang]
            bloecke = seite["body"][lang]
            teile = [f'<p class="docs-crumb">{html.escape(bereich["title"][lang])}</p>',
                     f'<h1>{html.escape(seite["title"][lang])}</h1>',
                     f'<p class="docs-lead">{text_zu_html(lead, zur_wurzel)}</p>']
            for block in bloecke:
                if block[0] == "img" and not os.path.exists(
                        os.path.join(HIER, "assets", lang, block[1])):
                    fehler.append(f"{lang}/{pfad}: Bild fehlt — assets/{lang}/{block[1]}")
                teile.append(block_zu_html(block, bild_praefix, zur_wurzel))

            if pos + 1 < len(kette):
                nb, ns = kette[pos + 1]
                ziel = seiten_pfad(nb, ns, lang)
                teile.append(f'<a class="docs-next" href="{relativ(pfad, ziel)}">'
                             f'<span>{UI[lang]["next"]}</span>{html.escape(ns["title"][lang])}</a>')
            else:
                teile.append(f'<p class="docs-next-end">{UI[lang]["faq_hint"]} '
                             f'<a href="{zur_wurzel}index.html#faq">'
                             f'{UI[lang]["faq_link"]}</a></p>')

            gegen = {"de": seiten_pfad(bereich, seite, "de"),
                     "en": "en/" + seiten_pfad(bereich, seite, "en")}
            text = baue_seite(bereiche, lang, pfad, seite["title"][lang], lead,
                              "\n".join(teile), gegen)
            if schreiben:
                ziel_datei = os.path.join(wurzel, pfad)
                os.makedirs(os.path.dirname(ziel_datei), exist_ok=True)
                open(ziel_datei, "w", encoding="utf-8").write(text)
            dateien += 1
            index.append({"u": pfad[len("docs/"):], "t": seite["title"][lang],
                          "s": bereich["title"][lang], "x": nur_text(bloecke, lead)[:1400]})

        # Übersichtsseite
        karten = []
        for bereich in bereiche:
            eintraege = "".join(
                f'<li><a href="{relativ("docs/index.html", seiten_pfad(bereich, s, lang))}">'
                f'{html.escape(s["title"][lang])}</a></li>' for s in bereich["pages"])
            karten.append(f'<section class="docs-card">'
                          f'<h2>{html.escape(bereich["title"][lang])}</h2>'
                          f"<ul>{eintraege}</ul></section>")
        inhalt = (f'<h1>{UI[lang]["docs"]}</h1>'
                  f'<p class="docs-lead">{UI[lang]["overview_lead"]}</p>'
                  f'<div class="docs-cards">{"".join(karten)}</div>')
        text = baue_seite(bereiche, lang, "docs/index.html", UI[lang]["docs"],
                          UI[lang]["overview_lead"], inhalt,
                          {"de": "docs/index.html", "en": "en/docs/index.html"})
        if schreiben:
            ziel = os.path.join(wurzel, "docs", "index.html")
            os.makedirs(os.path.dirname(ziel), exist_ok=True)
            open(ziel, "w", encoding="utf-8").write(text)
            open(os.path.join(wurzel, "docs", "search-index.json"), "w", encoding="utf-8").write(
                json.dumps(index, ensure_ascii=False, separators=(",", ":")))
            open(os.path.join(wurzel, "docs", "docs.css"), "w", encoding="utf-8").write(CSS)
            open(os.path.join(wurzel, "docs", "docs.js"), "w", encoding="utf-8").write(JS)
        dateien += 1

    return dateien, fehler


# ---------------------------------------------------------------- CSS und JS

CSS = """/* Erzeugt von build-docs.py — Änderungen dort vornehmen, nicht hier. */
:root {
  --bg: #F7F5F0; --bg-raise: #FFFFFF; --ink: #1C1C1E;
  --ink-2: rgba(28,28,30,0.64); --ink-3: rgba(28,28,30,0.42);
  --line: rgba(28,28,30,0.12); --accent: #0A66D0; --accent-ink: #FFFFFF;
  --accent-wash: rgba(10,102,208,0.08); --shot-edge: rgba(28,28,30,0.14);
  --shadow-soft: 0 16px 44px -22px rgba(30,34,44,0.38);
  --code-bg: #15171B; --code-ink: #E9ECF2;
  --sans: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", system-ui, sans-serif;
  --mono: ui-monospace, "SF Mono", "SFMono-Regular", Menlo, Consolas, monospace;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #131315; --bg-raise: #1D1D20; --ink: #F4F4F6;
    --ink-2: rgba(244,244,246,0.66); --ink-3: rgba(244,244,246,0.42);
    --line: rgba(244,244,246,0.14); --accent: #409CFF; --accent-ink: #0B1420;
    --accent-wash: rgba(64,156,255,0.12); --shot-edge: rgba(244,244,246,0.16);
    --shadow-soft: 0 16px 44px -22px rgba(0,0,0,0.7);
    --code-bg: #0C0E11; --code-ink: #DFE3EA;
  }
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }
body { font-family: var(--sans); background: var(--bg); color: var(--ink);
       font-size: 17px; line-height: 1.65; -webkit-font-smoothing: antialiased; }
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; border-radius: 4px; }
img { max-width: 100%; height: auto; display: block; }
code { font-family: var(--mono); font-size: 0.85em; background: var(--accent-wash);
       padding: 2px 6px; border-radius: 5px; }
kbd { font-family: var(--mono); font-size: 0.82em; background: var(--bg-raise);
      border: 1px solid var(--line); border-bottom-width: 2px; border-radius: 6px;
      padding: 2px 7px; white-space: nowrap; }
.wrap { max-width: 1180px; margin: 0 auto; padding: 0 28px; }

header.site { position: sticky; top: 0; z-index: 20; background: var(--bg);
  border-bottom: 1px solid var(--line); }
.site-row { display: flex; align-items: center; gap: 24px; min-height: 58px; }
.brand { display: flex; align-items: center; gap: 10px; font-weight: 700; color: var(--ink); }
.brand:hover { text-decoration: none; }
.brand svg { border-radius: 7px; display: block; }
nav.main { margin-left: auto; display: flex; gap: 26px; font-size: 15px; }
nav.main a { color: var(--ink-2); }
nav.main a:hover { color: var(--ink); text-decoration: none; }
.lang { font-size: 13px; font-weight: 600; color: var(--ink-3);
  border: 1px solid var(--line); border-radius: 7px; padding: 3px 9px; }
.lang:hover { color: var(--ink); border-color: var(--ink-3); text-decoration: none; }

.docs-layout { display: grid; grid-template-columns: 260px minmax(0, 1fr);
  gap: clamp(32px, 5vw, 72px); align-items: start; padding-top: 44px; padding-bottom: 72px; }
.docs-side { position: sticky; top: 84px; max-height: calc(100vh - 120px); overflow-y: auto;
  padding-right: 8px; }
.docs-search { position: relative; margin-bottom: 22px; }
.docs-search input { width: 100%; font: inherit; font-size: 15px; color: var(--ink);
  background: var(--bg-raise); border: 1px solid var(--line); border-radius: 9px;
  padding: 8px 12px; }
.docs-results { position: absolute; z-index: 30; left: 0; right: 0; top: calc(100% + 6px);
  list-style: none; background: var(--bg-raise); border: 1px solid var(--line);
  border-radius: 10px; box-shadow: var(--shadow-soft); overflow: hidden; }
.docs-results li a { display: block; padding: 9px 12px; color: var(--ink); font-size: 14.5px; }
.docs-results li a:hover, .docs-results li a:focus { background: var(--accent-wash);
  text-decoration: none; }
.docs-results .hit-section { display: block; color: var(--ink-3); font-size: 12.5px; }
.docs-results .empty { padding: 9px 12px; color: var(--ink-3); font-size: 14.5px; }
.docs-nav { display: flex; flex-direction: column; gap: 1px; font-size: 14.5px; }
.docs-nav a { color: var(--ink-2); padding: 4px 10px; border-radius: 7px; }
.docs-nav a:hover { color: var(--ink); background: var(--accent-wash); text-decoration: none; }
.docs-nav a.active { color: var(--accent); background: var(--accent-wash); font-weight: 600; }
.docs-nav-title { margin: 18px 0 4px; padding: 0 10px; font-size: 12.5px; font-weight: 700;
  letter-spacing: 0.04em; text-transform: uppercase; color: var(--ink-3); }

.docs-main { max-width: 46em; }
.docs-crumb { font-size: 13px; font-weight: 650; letter-spacing: 0.03em;
  text-transform: uppercase; color: var(--accent); }
.docs-main h1 { margin-top: 6px; font-size: clamp(1.9rem, 4vw, 2.5rem); line-height: 1.1;
  letter-spacing: -0.025em; font-weight: 780; }
.docs-lead { margin-top: 14px; font-size: 1.1rem; color: var(--ink-2); }
.docs-main h2 { margin-top: 38px; font-size: 1.28rem; letter-spacing: -0.015em; font-weight: 700; }
.docs-main p { margin-top: 14px; color: var(--ink-2); }
.docs-main ul, .docs-main ol { margin: 14px 0 0 1.15em; color: var(--ink-2); }
.docs-main li { margin: 6px 0; }
.docs-main pre { margin-top: 16px; background: var(--code-bg); color: var(--code-ink);
  font-family: var(--mono); font-size: 13px; line-height: 1.7; border-radius: 12px;
  padding: 16px 18px; overflow-x: auto; }
.docs-main pre code { background: none; padding: 0; font-size: inherit; color: inherit; }
.note { margin-top: 18px; padding: 14px 16px; background: var(--accent-wash);
  border-left: 3px solid var(--accent); border-radius: 0 9px 9px 0;
  color: var(--ink-2); font-size: 15.5px; }
figure { margin-top: 22px; }
.shot { border-radius: 12px; border: 1px solid var(--shot-edge);
  box-shadow: var(--shadow-soft); overflow: hidden; background: var(--bg-raise); }
.shot-phone { border-radius: 26px; width: min(300px, 78vw); }
@media (prefers-color-scheme: dark) {
  .shot { padding: 8px; background: rgba(244,244,246,0.07);
          border-color: rgba(244,244,246,0.28); }
}
.table-scroll { margin-top: 18px; overflow-x: auto; }
table { border-collapse: collapse; width: 100%; font-size: 15px; }
th, td { text-align: left; padding: 9px 12px; border-bottom: 1px solid var(--line);
  color: var(--ink-2); vertical-align: top; }
th { color: var(--ink); font-weight: 650; }
.kbd-table td:first-child { width: 1%; white-space: nowrap; }
.docs-next { display: block; margin-top: 46px; padding: 16px 18px; border: 1px solid var(--line);
  border-radius: 12px; background: var(--bg-raise); font-weight: 650; color: var(--ink); }
.docs-next:hover { border-color: var(--accent); text-decoration: none; }
.docs-next span { display: block; font-size: 12.5px; font-weight: 700; letter-spacing: 0.04em;
  text-transform: uppercase; color: var(--ink-3); }
.docs-next-end { margin-top: 46px; color: var(--ink-3); font-size: 15px; }
.docs-cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 20px; margin-top: 30px; }
.docs-card { border: 1px solid var(--line); border-radius: 14px; padding: 18px 20px;
  background: var(--bg-raise); }
.docs-card h2 { margin: 0 0 8px; font-size: 1.02rem; font-weight: 700; }
.docs-card ul { margin: 0; list-style: none; }
.docs-card li { margin: 5px 0; font-size: 15px; }

footer.site { border-top: 1px solid var(--line); padding: 34px 0 52px; font-size: 14.5px;
  color: var(--ink-3); }
.foot-grid { display: flex; flex-wrap: wrap; gap: 18px 48px; justify-content: space-between; }
.foot-links { display: flex; flex-wrap: wrap; gap: 10px 26px; }

@media (max-width: 900px) {
  .docs-layout { grid-template-columns: 1fr; padding-top: 28px; }
  .docs-side { position: static; max-height: none; overflow: visible; }
  .docs-nav { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); }
  .docs-nav-title { grid-column: 1 / -1; }
}
"""

JS = r"""/* Erzeugt von build-docs.py — Suche über einen vorab gebauten JSON-Index.
   Keine Fremdbibliothek: der Index wird beim ersten Tastendruck EINMAL geladen und danach im
   Speicher gefiltert. Rangfolge: Titel-Präfix, Titel-Teiltreffer, Bereich, Fließtext.
   Die Trefferliste wird ausschliesslich über DOM-Methoden und textContent gebaut. */
(function () {
  var input = document.getElementById("docs-q");
  var list = document.getElementById("docs-results");
  if (!input || !list) return;
  var index = null, loading = false;

  function fold(s) {
    return s.toLowerCase()
      .replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss")
      .normalize("NFD").replace(/[̀-ͯ]/g, "");
  }

  function score(entry, q) {
    var t = fold(entry.t);
    if (t.indexOf(q) === 0) return 100;
    if (t.indexOf(q) >= 0) return 70;
    if (fold(entry.s).indexOf(q) >= 0) return 40;
    if (fold(entry.x).indexOf(q) >= 0) return 20;
    return 0;
  }

  function clear() {
    while (list.firstChild) list.removeChild(list.firstChild);
  }

  function render(q) {
    clear();
    if (!q || !index) { list.hidden = true; return; }
    var hits = index.map(function (e) { return { e: e, s: score(e, q) }; })
                    .filter(function (h) { return h.s > 0; })
                    .sort(function (a, b) { return b.s - a.s; })
                    .slice(0, 8);
    if (!hits.length) {
      var empty = document.createElement("li");
      empty.className = "empty";
      empty.textContent = input.getAttribute("data-empty") || "";
      list.appendChild(empty);
      list.hidden = false;
      return;
    }
    hits.forEach(function (hit) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.setAttribute("href", hit.e.u);
      var section = document.createElement("span");
      section.className = "hit-section";
      section.textContent = hit.e.s;
      a.appendChild(section);
      a.appendChild(document.createTextNode(hit.e.t));
      li.appendChild(a);
      list.appendChild(li);
    });
    list.hidden = false;
  }

  input.addEventListener("input", function () {
    if (!index && !loading) {
      loading = true;
      fetch(input.getAttribute("data-index"))
        .then(function (r) { return r.json(); })
        .then(function (data) { index = data; render(fold(input.value.trim())); })
        .catch(function () { loading = false; });
      return;
    }
    render(fold(input.value.trim()));
  });

  input.addEventListener("keydown", function (event) {
    if (event.key === "Escape") { input.value = ""; render(""); return; }
    if (event.key === "ArrowDown") {
      var first = list.querySelector("a");
      if (first) { event.preventDefault(); first.focus(); }
    }
  });

  document.addEventListener("click", function (event) {
    if (!list.contains(event.target) && event.target !== input) list.hidden = true;
  });
})();
"""


def main():
    bereiche = lade_bereiche()
    schreiben = "--check" not in sys.argv
    dateien, fehler = baue(bereiche, schreiben=schreiben)

    je_sprache = {lang: sum(len(b["pages"]) for b in bereiche) for lang in SPRACHEN}
    print(f"Bereiche: {len(bereiche)} · Seiten je Sprache: {je_sprache['de']} "
          f"· Dateien: {dateien}")
    for bereich in bereiche:
        for seite in bereich["pages"]:
            for feld in ("title", "lead", "body"):
                fehlend = [l for l in SPRACHEN if not seite[feld].get(l)]
                if fehlend:
                    fehler.append(f"{bereich['slug']['de']}/{seite['slug']['de']}: "
                                  f"{feld} fehlt für {', '.join(fehlend)}")
    if fehler:
        print("\n\033[1;31mProbleme:\033[0m")
        for f in fehler:
            print("  " + f)
        return 1
    print("\033[1;32m✓ beide Sprachbäume gebaut, alle Bilder vorhanden.\033[0m")
    return 0


if __name__ == "__main__":
    sys.exit(main())
