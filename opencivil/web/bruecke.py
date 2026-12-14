"""
opencivil/web/bruecke.py -- Welche Dateien der Browser laden muss.

VERANTWORTUNG:
Fuehrt Buch darueber, aus welchen Quelldateien der Rechenkern besteht, und
schreibt diese Liste nach ``web/kern/dateien.json`` -- dazu alle Dateien in
einem Stueck nach ``web/kern/quellen.json``. Der Faden in
``web/js/kern_arbeiter.js`` holt das Paket und legt jede Datei darin ins
Dateisystem von Pyodide -- danach ist ``import opencivil`` im Browser
dasselbe wie auf dem Rechner.

EIN PAKET STATT 214 DATEIEN:
Bis 2026-11-20 holte der Browser jede Datei fuer sich, nach der Liste. Auf
GitHub Pages kostet jede Anfrage ihre Zeit, und ein paar hundert laufen
nicht alle zugleich; jetzt ist es eine. Das Paket ist ein zweites, erzeugtes
Abbild des Quellcodes im Repo -- und damit etwas, das unbemerkt veralten
kann: :func:`quellen_stimmen` prueft im Test, dass es zu den vorhandenen
Dateien passt. Veraltet es, schlaegt der Test an, nicht erst die
veroeffentlichte Seite. Es ist Text und kein Archiv, JSON von Pfad zu
Inhalt: Git speichert davon nur, was sich aendert, und GitHub komprimiert
es beim Senden. Im Diff zeigt Git es nicht (``.gitattributes``) -- was sich
darin aendert, steht schon im Diff der Quelle.

JE DATEI EINE MARKE:
Neben jedem Pfad steht in der Liste seine Marke, die ersten zwoelf Zeichen
von SHA-256 ueber den Inhalt: ihr Diff zeigt, welche Kerndatei sich
aenderte, und der Test merkt, wenn das Neuschreiben vergessen ging. Das
Paket hat seine eigene Marke, in der Importtafel der Seite (unten): ein
geaenderter Kern hat damit eine neue Adresse, und aus dem Zwischenspeicher
kommt kein alter mehr. Ein schlichter statischer Server ohne Cache-Angabe
laesst den Browser nach Gefuehl zwischenspeichern -- so kam einmal
``blatt.py`` nach einer Aenderung noch alt.

UND DAS NOTIZBUCH:
Die ganze Formelsammlung (:func:`opencivil.bericht.formelsammlung.laeufe`)
haengt an keinem Projekt -- rechnen muss man sie trotzdem: zwei Projekte, die
zusammen jeden Nachweis fuehren. Unter Pyodide dauerte das Sekunden. Darum
rechnet sie die Bruecke und legt sie fertig ab, als Seiten des Notizbuchs: je
Formel, je Thema, je Modul eine, im Ordner ``notizbuch/`` -- ohne
anzufassen, was dort von Hand steht (:mod:`opencivil.notizbuch.tresor`). Dazu das
Verzeichnis aller Seiten, ``web/kern/notizbuch.json``: GitHub Pages zeigt
keinen Ordnerinhalt, die Oberflaeche erfaehrt nur so, welche Seiten es gibt.
Die Seiten selbst holt sie ohne Marke und ohne Zwischenspeicher -- eine in
Obsidian geaenderte Notiz steht damit nach dem Hochladen gleich da; eine neue
erst, wenn die Bruecke sie ins Verzeichnis geschrieben hat.

MARKEN AUCH FUER DIE OBERFLAECHE:
Dasselbe traf die Module der Oberflaeche: nach einer Aenderung kam einmal ein
altes ``nachweise.js`` zum neuen Kern. Darum schreibt die Bruecke in
``web/index.html`` eine Importtafel (``<script type="importmap">``): je Modul
unter ``web/js/``, fuer das Paket und fuer das Verzeichnis des Notizbuchs
die Adresse mit Marke, dazu die Stilblaetter mit Marke. Die Module selbst bleiben, wie sie sind
-- ``import './dom.js'`` fuehrt ueber die Tafel auf ``./dom.js?v=Marke``.
So haengt alles an der Seite: wer sie neu laedt, bekommt den Rest im selben
Stand. Ohne Marke bleiben nur die Fremdbibliotheken unter ``web/vendor/``;
die aendern sich nur, wenn jemand bewusst eine neue Fassung einlegt.

UND OHNE NETZ:
Der Service Worker ``sw.js`` legt in einen Speicher des Browsers, was die
Seite zum Starten braucht; danach geht sie auch ohne Netz auf. Er liegt im
Wurzelverzeichnis, damit er auch die Wurzel abdeckt, die veroeffentlichte
Adresse. Was in den Speicher gehoert, schreibt die Bruecke in ihn hinein wie
die Marken in die Seite (:func:`vorrat`): alles mit Marke, und je Ordner
unter ``web/vendor/`` dessen Dateien, mit einer Marke ueber den ganzen
Ordner (:func:`fremdmarke`). Aendert sich etwas, aendert sich ``sw.js``,
und der Browser installiert ihn neu. Ohne diese Liste muesste er raten, was
die Seite gleich braucht -- und ohne Netz fehlte, was er beim ersten Besuch
nicht gesehen hat.

UND DIE FREMDPAKETE:
Im Manifest steht auch, welche Fremdpakete unter ``web/vendor/pyodide/``
beiliegen (:func:`mitgelieferte_pakete`): Importname -> Paketname, gelesen aus
den Dateien, die dort liegen, und aus ``pyodide-lock.json``. Die App «Python»
laedt nur diese (:mod:`opencivil.konsole.pakete`). Eine zweite, von Hand
gefuehrte Liste gibt es nicht: was ``werkzeug/pyodide_holen.py`` hinlegt,
steht nach dem naechsten Lauf der Bruecke im Manifest. Darum liegt das
Manifest auch im Paket, an seinem Platz neben ``opencivil/``: die Konsole
liest es im Browser wie auf dem Rechner.

UND DER HAFTUNGSAUSSCHLUSS:
Er steht im Kern (:mod:`opencivil.haftung`) und muss doch da sein, bevor der
Kern geladen ist: wer die Seite zum ersten Mal oeffnet, liest ihn, waehrend
Python laedt. Darum schreibt ihn die Bruecke in die Seite wie die Marken,
zwischen eigene Kommentare: in den Ladeschirm Urheber, Adresse und den
kurzen Satz (:func:`urheber`), nach ihm den ganzen Text als Vorlage mit
seiner Fassung (:func:`haftung`). Die Oberflaeche liest ihn dort
(``web/js/haftung.js``) und fragt den Kern nicht danach.

UND DIE FASSUNG:
Ebenso die Nummer der Fassung (:mod:`opencivil.fassung`) mit der
Datenfassung, und was sie neu bringt, je Sprache
(:func:`fassungsvorlage`): «Über» und die Einstellungen zeigen sie, auch
wenn der Kern nicht startet (``web/js/fassung.js``).

UND DIE SPRACHEN:
Je Sprache ausser Deutsch die Tafel der Seite, ``web/sprachen/<sprache>.json``,
und in ``web/js/sprache.js`` die Liste der Sprachen
(:func:`sprachen_schreiben`, :mod:`opencivil.web.seitensprache`).

WARUM ALLE DATEIEN UND NICHT NUR DIE GEBRAUCHTEN:
Man koennte die Liste auf das beschraenken, was :mod:`opencivil.web.dienst`
einbindet. Dann muesste die Regel aber bei jeder neuen Einbindung nachgezogen
werden, und wer das vergisst, merkt es erst im Browser. Ein paar Dutzend
Kilobyte sind der bessere Handel.

AUFRUF::

    python3 -m opencivil.web.bruecke    # schreibt web/kern/, Marken, Haftung und Fassung in web/index.html, sw.js
"""

from __future__ import annotations

import functools
import hashlib
import html
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from opencivil import fassung as fassungsmodul
from opencivil import haftung as haftungstext
from opencivil.core.sprache import SPRACHEN, auf
from opencivil.notizbuch import erzeugen, tresor
from opencivil.projekt.datenfassung import DATENFASSUNG
from opencivil.web import seitensprache

WURZEL = Path(__file__).resolve().parents[2]
PAKET = WURZEL / "opencivil"
MANIFEST = WURZEL / "web" / "kern" / "dateien.json"
QUELLEN = WURZEL / "web" / "kern" / "quellen.json"
PYODIDE = WURZEL / "web" / "vendor" / "pyodide"
NOTIZBUCH = WURZEL / "notizbuch"
VERZEICHNIS = WURZEL / "web" / "kern" / "notizbuch.json"
SEITE = WURZEL / "web" / "index.html"
STIL = WURZEL / "web" / "css"
SW = WURZEL / "sw.js"
FREMD = WURZEL / "web" / "vendor"

#: Was der Service Worker zuerst aus dem Netz holt und nur ohne Netz aus
#: seinem Speicher: die Seiten, in denen die Marken stehen, und was keine
#: traegt. Der Rest des Vorrats kommt aus :func:`vorrat`.
SEITEN = ("./", "web/", "web/manifest.webmanifest", "web/favicon.svg")

#: Was unter ``web/vendor/`` nur erlaeutert: nicht im Speicher, nicht in der Marke.
ERLAEUTERUNGEN = (".md", ".txt")

# Zwischen diesen beiden Kommentaren schreibt die Bruecke -- in der Seite
# und im Service Worker.
_MARKEN = "Versionsmarken: geschrieben von «python3 -m opencivil.web.bruecke», nicht von Hand ändern"
ANFANG = f"<!-- {_MARKEN} -->"
ENDE = "<!-- Ende der Versionsmarken -->"
SW_ANFANG = f"// {_MARKEN}"
SW_ENDE = "// Ende der Versionsmarken"
# Und zwischen diesen den Haftungsausschluss (:mod:`opencivil.haftung`): im
# Ladeschirm den Urheber, nach ihm den ganzen Text.
_GESCHRIEBEN = "geschrieben von «python3 -m opencivil.web.bruecke», nicht von Hand ändern"
URHEBER_ANFANG = f"<!-- Urheber: {_GESCHRIEBEN} -->"
URHEBER_ENDE = "<!-- Ende des Urhebers -->"
HAFTUNG_ANFANG = f"<!-- Haftungsausschluss: {_GESCHRIEBEN} -->"
HAFTUNG_ENDE = "<!-- Ende des Haftungsausschlusses -->"
# Und zwischen diesen die Fassung (:mod:`opencivil.fassung`).
FASSUNG_ANFANG = f"<!-- Fassung: {_GESCHRIEBEN} -->"
FASSUNG_ENDE = "<!-- Ende der Fassung -->"


def kerndateien() -> List[str]:
    """
    Alle Quelldateien des Kerns, als Pfade vom Projektverzeichnis aus.

    Sortiert, damit das Manifest bei gleichem Stand Zeichen fuer Zeichen gleich
    herauskommt und im Diff nur echte Aenderungen auftauchen.
    """
    return sorted(
        pfad.relative_to(WURZEL).as_posix()
        for pfad in PAKET.rglob("*.py")
        if "__pycache__" not in pfad.parts
    )


def marke(pfad: Path) -> str:
    """
    Die Versionsmarke einer Datei: die ersten zwoelf Zeichen von SHA-256 ueber
    ihren Inhalt. Windows-Zeilenenden zaehlen nicht -- sonst stimmte das
    Manifest nach einem Auschecken mit CRLF nicht mehr.
    """
    return tresor.pruefsumme(pfad.read_text(encoding="utf-8"))


#: Was in der Liste und im Paket obenan steht.
HINWEIS = ("Erzeugt von opencivil/web/bruecke.py. Nicht von Hand ändern -- "
           "nach jeder Änderung unter opencivil/ 'python3 -m "
           "opencivil.web.bruecke' laufen lassen.")


def manifest() -> dict:
    return {"hinweis": HINWEIS, "dateien": _mit_marken(), "pakete": mitgelieferte_pakete()}


def quellen() -> dict:
    """
    Das Paket fuer den Browser: Pfad -> Inhalt, fuer jede Datei von
    :func:`kerndateien` und fuer das Manifest -- was der Faden ins
    Dateisystem von Pyodide legt, so wie es im Repo liegt.
    """
    namen = [*kerndateien(), MANIFEST.relative_to(WURZEL).as_posix()]
    return {"hinweis": HINWEIS,
            "dateien": {name: (WURZEL / name).read_text(encoding="utf-8") for name in namen}}


def mitgelieferte_pakete() -> Dict[str, str]:
    """
    Importname -> Paketname, fuer jedes Fremdpaket, dessen Datei beiliegt --
    ``dateutil`` -> ``python-dateutil``. Sortiert, damit das Manifest bei
    gleichem Stand gleich herauskommt.
    """
    try:
        pakete = json.loads((PYODIDE / "pyodide-lock.json").read_text(encoding="utf-8"))["packages"]
    except (OSError, KeyError, ValueError):
        return {}
    heraus = {}
    for name, eintrag in pakete.items():
        if (PYODIDE / eintrag["file_name"]).is_file():
            for modul in eintrag.get("imports") or [name]:
                heraus[modul] = name
    return dict(sorted(heraus.items()))


def _mit_marken() -> Dict[str, str]:
    """Pfad -> Marke, in der Reihenfolge von :func:`kerndateien`."""
    return {name: marke(WURZEL / name) for name in kerndateien()}


def stimmt_ueberein() -> bool:
    """Ob das abgelegte Manifest den vorhandenen Dateien entspricht -- samt Marken."""
    if not MANIFEST.is_file():
        return False
    try:
        abgelegt = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return False
    return (abgelegt.get("dateien") == _mit_marken()
            and abgelegt.get("pakete") == mitgelieferte_pakete())


def schreiben(pfad: Path | None = None) -> Path:
    return _json_schreiben(Path(pfad) if pfad is not None else MANIFEST, manifest())


def quellen_stimmen() -> bool:
    """Ob das abgelegte Paket den vorhandenen Dateien entspricht, Zeichen fuer Zeichen."""
    try:
        return json.loads(QUELLEN.read_text(encoding="utf-8")) == quellen()
    except (OSError, json.JSONDecodeError):
        return False


def quellen_schreiben(pfad: Path | None = None) -> Path:
    """Schreibt das Paket -- nach dem Manifest, das darin liegt."""
    return _json_schreiben(Path(pfad) if pfad is not None else QUELLEN, quellen())


@functools.lru_cache(maxsize=1)
def notizbuch_seiten() -> Tuple[tresor.Seite, ...]:
    """Was der Code zum Notizbuch beitraegt -- einmal je Lauf gerechnet."""
    return tuple(erzeugen.seiten())


def notizbuch_plan(wurzel: Optional[Path] = None) -> tresor.Plan:
    """Was ein Lauf im Notizbuch schriebe, loeschte oder beanstandete."""
    return tresor.planen(notizbuch_seiten(), Path(wurzel) if wurzel else NOTIZBUCH)


def notizbuch_verzeichnis(wurzel: Optional[Path] = None) -> dict:
    """Das Verzeichnis aller Seiten, so wie die Oberflaeche es liest."""
    wurzel = Path(wurzel) if wurzel else NOTIZBUCH
    return {
        "hinweis": (
            "Erzeugt von opencivil/web/bruecke.py. Nicht von Hand ändern -- nach "
            "einer neuen Seite im Notizbuch 'python3 -m opencivil.web.bruecke' "
            "laufen lassen."
        ),
        "wurzel": "notizbuch/",
        "start": "Start",
        "seiten": tresor.verzeichnis(notizbuch_seiten(), wurzel),
        "anhaenge": tresor.anhaenge(wurzel),
    }


def notizbuch_schreiben(wurzel: Optional[Path] = None,
                        verzeichnis: Optional[Path] = None) -> tresor.Plan:
    """
    Schreibt die erzeugten Seiten und das Verzeichnis. Beanstandet der Plan
    etwas, bricht es ab, bevor eine Datei angefasst ist.
    """
    wurzel = Path(wurzel) if wurzel else NOTIZBUCH
    plan = notizbuch_plan(wurzel)
    tresor.ausfuehren(plan, wurzel)
    _json_schreiben(Path(verzeichnis) if verzeichnis else VERZEICHNIS,
                    notizbuch_verzeichnis(wurzel))
    return plan


def notizbuch_stimmt() -> bool:
    """Ob Seiten und Verzeichnis dem entsprechen, was der Code heute ergibt."""
    if not notizbuch_plan().nichts_zu_tun or not VERZEICHNIS.is_file():
        return False
    try:
        abgelegt = json.loads(VERZEICHNIS.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return False
    return abgelegt == json.loads(json.dumps(notizbuch_verzeichnis()))


def _json_schreiben(ziel: Path, daten: dict) -> Path:
    ziel.parent.mkdir(parents=True, exist_ok=True)
    ziel.write_text(json.dumps(daten, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return ziel


def stilblaetter() -> List[Path]:
    """
    Die Blaetter des Stils in der Reihenfolge ihrer Nummern -- so bindet die
    Seite sie ein, und so gelten sie: bei gleicher Spezifitaet gewinnt die
    Regel im spaeteren Blatt.
    """
    return sorted(STIL.glob("*.css"))


def tafeldateien() -> List[Path]:
    """
    Was ueber die Importtafel der Seite geht: jedes Modul der Oberflaeche, das
    Paket des Kerns, das Verzeichnis des Notizbuchs und die Tafeln der
    Sprachen (:func:`sprachen_schreiben`).
    """
    return sorted([*(SEITE.parent / "js").glob("*.js"), QUELLEN, VERZEICHNIS,
                   *seitensprache.dateien()])


def sprachen_stimmen() -> bool:
    """Ob die Tafeln der Sprachen und ihre Liste in ``sprache.js`` dem Kern entsprechen."""
    return (all(pfad.is_file() and pfad.read_text(encoding="utf-8") == inhalt
                for pfad, inhalt in seitensprache.tafeln().items())
            and _zerlegen(seitensprache.SPRACHMODUL, seitensprache.ANFANG,
                          seitensprache.ENDE)[1] == seitensprache.block())


def sprachen_schreiben() -> List[Path]:
    """
    Schreibt je Sprache ausser Deutsch die Tafel der Seite und in
    ``sprache.js`` die Liste der Sprachen (:mod:`opencivil.web.seitensprache`).
    """
    tafeln = seitensprache.tafeln()
    for pfad, inhalt in tafeln.items():
        pfad.parent.mkdir(exist_ok=True)
        if not pfad.is_file() or pfad.read_text(encoding="utf-8") != inhalt:
            pfad.write_text(inhalt, encoding="utf-8")
    _einsetzen(seitensprache.SPRACHMODUL, seitensprache.ANFANG, seitensprache.ENDE,
               seitensprache.block())
    return list(tafeln)


def versionsmarken() -> str:
    """
    Was in der Seite zwischen :data:`ANFANG` und :data:`ENDE` steht: die
    Stilblaetter und die Importtafel, jede Adresse mit der Marke ihrer Datei.
    """
    tafel = {"imports": {_adresse(pfad): _adresse(pfad, mit_marke=True)
                         for pfad in tafeldateien()}}
    zeilen = [
        *(f'<link rel="stylesheet" href="{_adresse(blatt, mit_marke=True)}">'
          for blatt in stilblaetter()),
        '<script type="importmap">',
        *json.dumps(tafel, indent=2).splitlines(),
        "</script>",
    ]
    return "".join(f"  {zeile}\n" for zeile in zeilen)


def _adresse(pfad: Path, *, mit_marke: bool = False, von: Path | None = None) -> str:
    """
    Die Adresse einer Datei von der Seite aus, auf Wunsch mit ihrer Marke --
    oder mit ``von`` vom Service Worker aus, ohne ``./``.
    """
    adresse = (pfad.relative_to(von).as_posix() if von is not None
               else f"./{pfad.relative_to(SEITE.parent).as_posix()}")
    return f"{adresse}?v={marke(pfad)}" if mit_marke else adresse


def versionsmarken_stimmen() -> bool:
    """Ob die Marken in der Seite zu den Dateien passen, auf die sie zeigen."""
    _, block, _ = _zerlegen(SEITE, ANFANG, ENDE)
    return block == versionsmarken()


def versionsmarken_schreiben(seite: Path | None = None) -> Path:
    """Ersetzt die Marken in der Seite; alles ausserhalb der beiden Kommentare bleibt."""
    return _einsetzen(Path(seite) if seite is not None else SEITE, ANFANG, ENDE,
                      versionsmarken())


def urheber() -> str:
    """Was im Ladeschirm unter der Marke steht: von wem, die Adresse, darunter der kurze Satz."""
    e = html.escape
    return (f'  <p class="lade-autor">von {e(haftungstext.URHEBER)}<br>{e(haftungstext.EMAIL)}</p>\n'
            f'  <p class="lade-haftung">{e(haftungstext.KURZ)}</p>\n')


def haftung() -> str:
    """
    Der ganze Haftungsausschluss als Vorlage, die die Seite nicht zeigt, bis
    ``web/js/haftung.js`` sie in ein Fenster legt -- mit seiner Fassung:
    welche jemand bestaetigt hat, merkt sich der Browser. Je Sprache ein
    Abschnitt; die Seite nimmt den ihrer Sprache.
    """
    e = html.escape
    adresse = e(haftungstext.EMAIL)
    link = f'<a href="mailto:{adresse}">{adresse}</a>'
    zeilen = [f'<template id="haftung" data-fassung="{haftungstext.fassung()}">']
    for sprache in SPRACHEN:
        zeilen += [
            f'  <div data-sprache="{sprache}">',
            f'    <p class="haftung-urheber">'
            f'{e(auf(haftungstext.VON, sprache)).replace(adresse, link, 1)}</p>',
            f"    <h3>{e(auf(haftungstext.TITEL, sprache))}</h3>",
            *(f"    <p>{e(auf(absatz, sprache))}</p>" for absatz in haftungstext.ABSAETZE),
        ]
        if sprache != "de":
            zeilen.append(f'    <p class="haftung-massgebend">'
                          f'{e(auf(haftungstext.MASSGEBEND, sprache))}</p>')
        zeilen.append("  </div>")
    zeilen.append("</template>")
    return "".join(f"{zeile}\n" for zeile in zeilen)


def haftung_stimmt() -> bool:
    """Ob Urheber und Haftungsausschluss in der Seite dem Kern entsprechen."""
    return (_zerlegen(SEITE, URHEBER_ANFANG, URHEBER_ENDE)[1] == urheber()
            and _zerlegen(SEITE, HAFTUNG_ANFANG, HAFTUNG_ENDE)[1] == haftung())


def haftung_schreiben(seite: Path | None = None) -> Path:
    """Ersetzt Urheber und Haftungsausschluss in der Seite; alles ausserhalb ihrer Kommentare bleibt."""
    ziel = Path(seite) if seite is not None else SEITE
    _einsetzen(ziel, URHEBER_ANFANG, URHEBER_ENDE, urheber())
    return _einsetzen(ziel, HAFTUNG_ANFANG, HAFTUNG_ENDE, haftung())


def fassungsvorlage() -> str:
    """
    Die Fassung als Vorlage, die die Seite nicht zeigt: Fassung und
    Datenfassung als Attribute, der Link zu allen Freigaben, dazu je Sprache,
    was die Fassung neu bringt. Die Sätze darum herum setzt
    ``web/js/fassung.js``, in der Sprache der Seite, und legt sie in «Über»
    und die Einstellungen.
    """
    e = html.escape
    nummer = fassungsmodul.FASSUNG
    zeilen = [
        f'<template id="fassung" data-fassung="{e(nummer)}" data-datenfassung="{DATENFASSUNG}">',
        # Ein Link, der erst mit einem Klick aufgeht und nicht sagt, von wo:
        # er schickt nichts (opencivil/haftung.py, «Was man eingibt»).
        f'  <a href="{e(fassungsmodul.FREIGABEN)}" target="_blank" rel="noopener noreferrer">'
        "alle Fassungen</a>",
    ]
    for sprache, saetze in fassungsmodul.neu(nummer).items():
        zeilen += [f'  <ul lang="{sprache}">', *(f"    <li>{e(satz)}</li>" for satz in saetze),
                   "  </ul>"]
    zeilen.append("</template>")
    return "".join(f"{zeile}\n" for zeile in zeilen)


def fassung_stimmt() -> bool:
    """Ob die Fassung in der Seite dem Kern entspricht."""
    return _zerlegen(SEITE, FASSUNG_ANFANG, FASSUNG_ENDE)[1] == fassungsvorlage()


def fassung_schreiben(seite: Path | None = None) -> Path:
    """Ersetzt die Fassung in der Seite; alles ausserhalb ihrer Kommentare bleibt."""
    return _einsetzen(Path(seite) if seite is not None else SEITE, FASSUNG_ANFANG, FASSUNG_ENDE,
                      fassungsvorlage())


def vorrat() -> dict:
    """
    Was der Service Worker in seinen Speicher legt, damit die Seite auch ohne
    Netz startet -- Pfade von der Wurzel aus:

    - ``seiten``: :data:`SEITEN`, die er zuerst aus dem Netz holt;
    - ``dateien``: die Stilblaetter und alles ueber die Importtafel, mit Marke;
    - ``fremd``: je Ordner unter ``web/vendor/`` seine Marke und seine
      Dateien -- ohne die Pakete der Konsole (``.whl``): numpy und pandas
      holt er erst, wenn ein Skript sie braucht.
    """
    return {
        "seiten": list(SEITEN),
        "dateien": [_adresse(pfad, mit_marke=True, von=WURZEL)
                    for pfad in [*stilblaetter(), *tafeldateien()]],
        "fremd": {
            f"{_adresse(ordner, von=WURZEL)}/": {
                "marke": fremdmarke(ordner),
                "dateien": [_adresse(datei, von=WURZEL) for datei in _fremddateien(ordner)
                            if datei.suffix != ".whl"],
            }
            for ordner in sorted(p for p in FREMD.iterdir() if p.is_dir())
        },
    }


def fremdmarke(ordner: Path) -> str:
    """
    Die Marke eines Ordners unter ``web/vendor/``: die ersten zwoelf Zeichen
    von SHA-256 ueber Namen und Inhalt jeder Datei darin, ausser den
    Erlaeuterungen. Eine neue Fassung von Pyodide gibt eine neue Marke, also
    einen neuen Speicher; eine Veroeffentlichung, die ihn nicht anruehrt,
    laesst die 13 MB liegen.
    """
    summe = hashlib.sha256()
    for datei in _fremddateien(ordner):
        summe.update(datei.relative_to(ordner).as_posix().encode("utf-8") + b"\0")
        summe.update(datei.read_bytes())
    return summe.hexdigest()[:12]


def _fremddateien(ordner: Path) -> List[Path]:
    return sorted(p for p in Path(ordner).rglob("*")
                  if p.is_file() and p.suffix not in ERLAEUTERUNGEN)


def vorrat_marken() -> str:
    """Was im Service Worker zwischen :data:`SW_ANFANG` und :data:`SW_ENDE` steht."""
    return f"const VORRAT = {json.dumps(vorrat(), indent=2, ensure_ascii=False)};\n"


def vorrat_stimmt() -> bool:
    """Ob der Vorrat im Service Worker zu den Dateien passt."""
    _, block, _ = _zerlegen(SW, SW_ANFANG, SW_ENDE)
    return block == vorrat_marken()


def vorrat_schreiben(datei: Path | None = None) -> Path:
    """Ersetzt den Vorrat im Service Worker; alles ausserhalb der beiden Kommentare bleibt."""
    return _einsetzen(Path(datei) if datei is not None else SW, SW_ANFANG, SW_ENDE,
                      vorrat_marken())


def _einsetzen(datei: Path, anfang: str, ende: str, block: str) -> Path:
    kopf, _, fuss = _zerlegen(datei, anfang, ende)
    datei.write_text(kopf + block + fuss, encoding="utf-8")
    return datei


def _zerlegen(datei: Path, anfang: str, ende: str) -> Tuple[str, str, str]:
    """
    Die Datei in drei Stuecke: bis und mit dem Anfangskommentar, was die
    Bruecke dazwischen schreibt, ab dem Endkommentar. Fehlt ein Kommentar,
    bricht es ab -- still nichts zu schreiben hiesse, das Alte bliebe stehen.
    """
    zeilen = datei.read_text(encoding="utf-8").splitlines(keepends=True)
    try:
        von = next(i for i, zeile in enumerate(zeilen) if zeile.strip() == anfang)
        bis = next(i for i, zeile in enumerate(zeilen) if zeile.strip() == ende and i > von)
    except StopIteration:
        raise ValueError(f"{datei}: der Kommentar «{anfang}» oder «{ende}» fehlt.") from None
    return "".join(zeilen[:von + 1]), "".join(zeilen[von + 1:bis]), "".join(zeilen[bis:])


if __name__ == "__main__":
    geschrieben = schreiben()
    print(f"{geschrieben.relative_to(WURZEL)}: {len(kerndateien())} Dateien")
    # Nach dem Manifest: es liegt im Paket.
    paket = quellen_schreiben()
    print(f"{paket.relative_to(WURZEL)}: {paket.stat().st_size / 1e6:.2f} MB")
    plan = notizbuch_schreiben()
    print(f"{NOTIZBUCH.relative_to(WURZEL)}/: {len(plan.schreiben)} geschrieben, "
          f"{len(plan.unveraendert)} unverändert, {len(plan.loeschen)} gelöscht"
          + (f", {len(plan.verwaist)} verwaist: {', '.join(plan.verwaist)}"
             if plan.verwaist else ""))
    print(f"{VERZEICHNIS.relative_to(WURZEL)}: "
          f"{len(notizbuch_verzeichnis()['seiten'])} Seiten")
    tafeln = sprachen_schreiben()
    print(f"{seitensprache.ORDNER.relative_to(WURZEL)}/: Tafeln für "
          f"{', '.join(p.stem for p in tafeln)}, "
          f"{len(seitensprache.saetze())} Sätze der Seite")
    # Zuletzt: die Marken der beiden Verzeichnisse haengen an dem, was eben
    # geschrieben wurde.
    seite = versionsmarken_schreiben()
    print(f"{seite.relative_to(WURZEL)}: Marken für {len(stilblaetter())} Stilblätter und "
          f"{len(tafeldateien())} Dateien")
    haftung_schreiben()
    print(f"{seite.relative_to(WURZEL)}: Haftungsausschluss in der Fassung {haftungstext.fassung()}")
    fassung_schreiben()
    print(f"{seite.relative_to(WURZEL)}: Fassung {fassungsmodul.FASSUNG}, "
          f"Datenfassung {DATENFASSUNG}")
    sw = vorrat_schreiben()
    print(f"{sw.relative_to(WURZEL)}: Vorrat aus "
          f"{len(stilblaetter()) + len(tafeldateien())} Dateien mit Marke "
          f"und den Ordnern unter {FREMD.relative_to(WURZEL)}/")
