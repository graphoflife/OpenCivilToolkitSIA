"""
werkzeug/sprachprobe.py -- was am Ausgang noch deutsch ist.

Die Sperrklinke (``werkzeug/sprachquellen.py``) liest den Code; diese Probe
fragt das Werkzeug selbst, in der Prüfsprache «xx»: jeder Satz, der durch
eine Vorlage geht, steht dort in ‹…›. Was ausserhalb steht und deutsch ist,
käme in jeder Sprache deutsch an. Gefragt werden:

- der Rechendienst: der Katalog, das Startbeispiel, Rechnung und Bericht des
  Startbeispiels und des Projekts mit jedem Nachweis;
- die Werkzeuge für Claude über dem Startbeispiel: die Projekte, die Arten,
  die Einträge, die Felder jeder Art und die Rechnung; ein Eintrag gelesen,
  angelegt, kopiert, die Sandbox zurückgesetzt, die Herleitung, und was
  Claude falsch fragen kann.

Gezählt wird je Anfrage zweierlei: was zur **Oberfläche** gehört (Schritt 7)
und was zur **Herleitung** (Schritt 8) -- das Protokoll, seine Kurzform, die
Formel eines Werts, die Gleichungen und Tabellen einer Karte
(:data:`HERLEITUNG`), dazu jeder Bericht und die Herleitung für Claude.
Der Name einer Formelseite im Notizbuch bleibt deutsch und zählt nicht
(:data:`NIE`), ebenso was im Projekt steht (:func:`gespeichert`): die
Namen eines Eintrags oder Lastfalls hat der Benutzer gegeben, sie stehen
in jeder Sprache, wie er sie schrieb.

Dazu, in Englisch, Französisch und Italienisch, die **Rückfälle**: eine
Übersetzung, die mit den Werten eines Satzes nicht aufgeht, fällt still auf
das Deutsche zurück (``T._in``) -- die Probe findet jede.
``python3 werkzeug/sprachprobe.py`` zeigt je Anfrage die Zahl, mit
``--zeigen`` die Zeilen der Oberfläche selbst; ``--zeigen herleitung``
gibt die Arbeitsliste der Herleitung: jede Zeile einmal, Zahlen als «#»,
mit ihrem Schlüssel und wie oft sie vorkommt. ``--nur rechnen`` fragt nur
die Anfragen, deren Name so beginnt.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from contextlib import contextmanager
from functools import lru_cache
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, FrozenSet, Iterator, List, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))

import sprachquellen  # noqa: E402 -- setzt auch den Pfad zum Repo

from opencivil.core.sprache import PRUEFSPRACHE, SPRACHEN  # noqa: E402
from opencivil.core.sprache import text as _text  # noqa: E402
from opencivil.core.sprache.text import Satz  # noqa: E402

#: Was in der Prüfsprache übersetzt ist: ‹…›, ein eingesetzter Wert steht
#: dazwischen in ›…‹ und bleibt.
_MARKIERT = re.compile(r"‹[^‹›]*›")


def _ohne_marken(text: str) -> str:
    """
    ``text`` ohne alles Übersetzte -- auch verschachtelt: ein übersetzter
    Satz, in einen anderen eingesetzt, steht in dessen ›…‹ in eigenen ‹…›.
    Bis 2026-12-14 ging das nur eine Ebene tief, und rund hundert Zeilen
    zählten als deutsch, obwohl sie übersetzt waren.
    """
    while True:
        # Ein Leerschlag, wo ein Stück war: sonst klebten zwei Reste zu einem
        # Wort («1Kern»), und ein Name darin bliebe unerkannt.
        kuerzer = _MARKIERT.sub(" ", text)
        if kuerzer == text:
            return text
        text = kuerzer



_INDEX = sprachquellen.INDEX

#: Die Sprachen, in denen die Probe Rückfälle sucht.
UEBERSETZT = tuple(s for s in SPRACHEN if s != "de")


#: Die Teile, in die die Probe zählt: Schritt 7 und Schritt 8.
TEILE = ("oberflaeche", "herleitung")

#: Unter diesen Schlüsseln einer Antwort steht die Herleitung (Schritt 8),
#: dazu das Formelzeichen eines Werts, in LaTeX wie sie.
HERLEITUNG = frozenset({"protokoll", "kurzform", "latex", "bloecke", "symbol"})

#: Was in jeder Sprache deutsch bleibt: der Name einer Seite im Notizbuch und
#: der Schlüssel einer Gruppe der Maske -- die Seite zeigt ihren Titel.
NIE = frozenset({"formelseite", "schluessel"})


#: Wo ein gespeichertes Projekt freien Text des Benutzers trägt.
FREITEXT = frozenset({"name", "beschreibung", "code", "datenblatt"})


def gespeichert(*projekte: Any) -> Tuple[str, ...]:
    """
    Der freie Text in den Projekten (:data:`FREITEXT`), als das, was
    gespeichert würde, der längste zuerst: Namen, Beschreibungen, das
    Datenblatt eines Werts, das Skript der App «Python». Was die Probe davon
    in einer Antwort findet, kommt vom Benutzer und zählt nicht. Bis
    2026-12-16 zählte es mit, und neun von zehn Zeilen der Oberfläche waren
    Namen wie «Feld» oder «P1 – GZT Wind».
    Nicht dabei sind die Stellungen der Schalter («oben», «normal»): sie
    verdeckten ein Wort der Oberfläche, das noch nicht übersetzt ist.
    """
    texte: set = set()

    def sammeln(wert: Any, schluessel: str = "") -> None:
        if isinstance(wert, dict):
            for k, innen in wert.items():
                sammeln(innen, k)
        elif isinstance(wert, (list, tuple)):
            for innen in wert:
                sammeln(innen, schluessel)
        elif isinstance(wert, str) and schluessel in FREITEXT:
            # Ein Text über mehrere Zeilen -- das Skript -- kommt Zeile um Zeile an.
            texte.update(z.strip() for z in [wert, *wert.splitlines()] if z.strip())

    for projekt in projekte:
        sammeln(projekt.als_dict())
    # Im Bericht steht ein Name maskiert: «Ohne L_e» als «Ohne L\_e» im
    # Markdown, im LaTeX ebenso, in einer Formel als \text{…}.
    from opencivil.bericht.markdown import text_markdown
    from opencivil.core.latex import text_latex
    texte |= {f(t) for t in texte for f in (text_markdown, text_latex)}
    return tuple(sorted(texte, key=lambda t: (-len(t), t)))


#: Kurze deutsche Wörter, die :func:`sprachquellen.deutsch` nicht sieht – es
#: sucht Nomen von vier Buchstaben an und Umlaute. Am Ausgang ist ausserhalb
#: von ‹…› nur, was durch keine Vorlage ging: dort ist «und» oder «unten»
#: deutsch («Aus N und M», «ε oben/unten», bis 2026-12-17 ungezählt). Im
#: Quelltext zählt die Liste nicht: dort ist «unten» oft ein Schlüssel.
KURZE_WOERTER = frozenset({
    "aus", "bei", "bis", "das", "dem", "den", "der", "die", "ein", "eine", "für", "im",
    "kein", "keine", "links", "mit", "nach", "nicht", "oben", "oder", "ohne", "rechts",
    "über", "und", "unten", "unter", "vom", "von", "zum", "zur"})

_WOERTER = re.compile(r"(?<![\\\w])[^\W\d_]+")


@lru_cache(maxsize=1)
def wortschatz() -> FrozenSet[str]:
    """
    Die Wörter der deutschen Vorlagen, die in keiner Übersetzung stehen
    (klein, von drei Buchstaben an): «drainiert», «zwischen», «Zug». Ein
    Wort, das auch eine andere Sprache braucht («Moment», «max»), zählt
    nicht. Vorschlag der Durchsicht vom 2026-12-17: ein Wort ist deutsch,
    weil es eines ist, nicht weil es aussieht wie ein Nomen.
    """
    from opencivil.core.sprache import sprachmodul
    wort = re.compile(r"[^\W\d_]{3,}")
    feld, begriff = re.compile(r"\{[^{}]*\}"), re.compile(r"\[[^\[\]]*\]")
    deutsch_, fremd = set(), set()
    for sprache in UEBERSETZT:
        modul = sprachmodul(sprache)
        for vorlage, uebersetzung in modul.SAETZE.items():
            deutsch_.update(w.lower() for w in wort.findall(feld.sub(" ", vorlage.split("|")[0])))
            fremd.update(w.lower() for w in wort.findall(
                feld.sub(" ", begriff.sub(" ", uebersetzung))))
        fremd.update(w.lower() for w in wort.findall(" ".join(map(str, modul.NORMSTELLE.values()))))
    return frozenset(deutsch_ - fremd)


def deutsch_am_ausgang(zeile: str, satz: Optional[bool] = None) -> bool:
    """
    Ob ``zeile`` deutsch ist (:func:`sprachquellen.deutsch`), auch an einem
    kurzen Wort (:data:`KURZE_WOERTER`) in einem Text mit Leerzeichen oder an einem Teil eines Worts mit
    Bindestrich («Momenten-Krümmungs-Linie»). ``satz``: ob die Zeile, wie sie
    ankam, ein Leerzeichen hatte – ohne gespeicherte Namen stünde in einer
    Kennung wie «q1.nachweis.Feld.d» eines, wo der Name war.
    """
    if satz is None:
        satz = any(z.isspace() for z in zeile.strip())
    if sprachquellen.deutsch(zeile):
        return True
    woerter = _WOERTER.findall(zeile)
    if satz and any(w.lower() in wortschatz() for w in woerter):
        return True
    # Allein ist ein kurzes Wort ein Schlüssel, die Stellung «unten» eines Schalters.
    return ((satz and any(w in KURZE_WOERTER for w in woerter))
            or any(sprachquellen.deutsch(teil) for wort in re.findall(r"\S+", zeile)
                   if "-" in wort for teil in wort.split("-")))


def _ohne_gespeichertes(zeile: str, texte: Tuple[str, ...]) -> str:
    """``zeile`` ohne die gespeicherten ``texte`` -- ein Name ganz, nie ein Stück eines Worts."""
    for text in texte:
        if text in zeile:
            zeile = re.sub(rf"(?<!\w){re.escape(text)}(?!\w)", " ", zeile)
    return zeile


def deutsche_zeilen(daten: Any, herleitung: bool = False,
                    texte: Tuple[str, ...] = ()) -> Iterator[Tuple[str, str, str]]:
    """
    Je deutsche Zeile in einer Antwort, ausserhalb von ‹…›, ihr Teil
    (:data:`TEILE`), der Schlüssel, unter dem sie steht, und sie selbst --
    über jeden Text darin, nie über die Schlüssel. Mit ``herleitung`` zählt
    alles zur Herleitung. Was in ``texte`` steht (:func:`gespeichert`),
    zählt nicht.
    """
    def gehen(wert: Any, teil: str, wo: str) -> Iterator[Tuple[str, str, str]]:
        if isinstance(wert, dict):
            for schluessel, innen in wert.items():
                if schluessel not in NIE:
                    yield from gehen(innen, TEILE[1] if schluessel in HERLEITUNG else teil,
                                     str(schluessel))
        elif isinstance(wert, (list, tuple)):
            for innen in wert:
                yield from gehen(innen, teil, wo)
        elif isinstance(wert, str):
            # Eine Antwort an Claude ist JSON als Text: gelesen werden ihre
            # Werte, nicht die Schlüssel («art», «heisst», «von») – die sind
            # Namen der Schnittstelle wie im gespeicherten Projekt.
            if wert.lstrip().startswith(("{", "[")):
                try:
                    innen = json.loads(wert)
                except ValueError:
                    innen = None
                if isinstance(innen, (dict, list)):
                    yield from gehen(innen, teil, wo)
                    return
            for z in _ohne_marken(wert).splitlines():
                # Ein Kommentar im LaTeX des Berichts ist Quelltext: gelesen
                # wird er nicht, er bleibt deutsch wie die Kommentare im Code.
                if wo == "tex" and z.lstrip().startswith("%"):
                    continue
                # «⸢…⸣»: das Wort einer Wahl, in eine Vorlage eingesetzt (siehe
                # ``_feld`` in opencivil/core/sprache/text.py) -- deutsch in jeder Sprache.
                # Ohne Leerzeichen ist die Zeile ein Schlüssel oder eine Kennung
                # («q1.nachweis.holz.Feld.M_Rd»): daraus nimmt die Probe nur, was
                # ein Benutzer schrieb; ein Name der Schnittstelle bliebe sonst
                # als Lücke stehen, und die Teile hiessen Wörter.
                satz = any(c.isspace() for c in z.strip())
                weg = texte if satz else tuple(t for t in texte if t not in (*schnittstelle(), *ERFUNDEN))
                if "⸢" in z or deutsch_am_ausgang(_INDEX.sub(" ", _ohne_gespeichertes(z, weg)), satz):
                    yield teil, wo, z.strip()

    yield from gehen(daten, TEILE[1] if herleitung else TEILE[0], "")


def deutsch_in(daten: Any, herleitung: bool = False,
               texte: Tuple[str, ...] = ()) -> Dict[str, List[str]]:
    """Die deutschen Zeilen einer Antwort je Teil (:func:`deutsche_zeilen`)."""
    gefunden: Dict[str, List[str]] = {teil: [] for teil in TEILE}
    for teil, _, zeile in deutsche_zeilen(daten, herleitung, texte):
        gefunden[teil].append(zeile)
    return gefunden


def nicht_schlicht(daten: Any, wo: str = "") -> List[str]:
    """
    Wo in ``daten`` ein Satz steht (:class:`T` und seine Verwandten) statt
    gewöhnlichem Text. Was gespeichert wird, ist gewöhnlicher Text: eine
    Vorlage darin wechselte mit der Sprache. Die Stellung eines Schalters
    (``Wahl``) ist ein fester Schlüssel und darf.
    """
    if isinstance(daten, dict):
        return [o for k, w in daten.items() for o in nicht_schlicht(w, f"{wo}.{k}")]
    if isinstance(daten, (list, tuple)):
        return [o for i, w in enumerate(daten) for o in nicht_schlicht(w, f"{wo}[{i}]")]
    return [wo] if isinstance(daten, Satz) else []


def angelegt(sprache: str) -> Any:
    """
    Ein neues Projekt in ``sprache``, darin in jeder App ein Eintrag
    angelegt und einer kopiert -- als das, was gespeichert würde.
    """
    from opencivil.projekt import Projekt
    from opencivil.projekt.projekt import APPLISTEN
    projekt = Projekt.neu(sprache=sprache)
    for liste in sorted(APPLISTEN):
        eintrag = projekt.eintrag_anlegen(liste, sprache)
        projekt.eintrag_kopieren(eintrag.kennung, sprache)
    return projekt.als_dict()


# ===========================================================================
# Die Anfragen
# ===========================================================================

#: Eine Anfrage: ihr Name und ihr Aufruf in einer Sprache.
Anfrage = Tuple[str, Callable[[str], Any]]


def _dienst(name: str, rumpf: str) -> Callable[[str], Any]:
    from opencivil.web import dienst
    return lambda sprache: json.loads(dienst.bearbeite_json(name, rumpf, sprache))


def _claude() -> Iterator[Anfrage]:
    """Die Werkzeuge für Claude über dem Startbeispiel -- je Sprache ein eigener Zugang."""
    from opencivil.mcp import server
    from opencivil.projekt import Mappe, Projekt
    from opencivil.projekt.feldkatalog import eintragsklassen

    zugaenge: Dict[str, server.Server] = {}

    def aufruf(werkzeug: str, **argumente: Any) -> Callable[[str], Any]:
        def rufen(sprache: str) -> Any:
            if sprache not in zugaenge:
                zugaenge[sprache] = server.Server(sprache=lambda: sprache)
                zugaenge[sprache].sitzung.mappe = Mappe([Projekt.beispiel()])
            antwort = zugaenge[sprache].antwort({
                "jsonrpc": "2.0", "id": 1, "method": "tools/call",
                "params": {"name": werkzeug, "arguments": argumente}})
            return antwort["result"]["content"][0]["text"]
        return rufen

    for name in ("projekte", "arten", "eintraege", "rechnen"):
        yield f"claude {name}", aufruf(name)
    for art in sorted(eintragsklassen(Projekt)):
        yield f"claude felder {art}", aufruf("felder", art=art)
    platte = {"eintrag": "q1", "app": "querschnitte"}
    yield "claude eintrag_lesen", aufruf("eintrag_lesen", **platte)
    yield "claude herleitung", aufruf("herleitung", **platte)
    yield "claude eintrag_kopieren", aufruf("eintrag_kopieren", **platte)
    yield "claude eintrag_anlegen", aufruf("eintrag_anlegen", app="querschnitte")
    yield "claude sandbox_zuruecksetzen", aufruf("sandbox_zuruecksetzen", app="querschnitte")
    # Was Claude falsch fragen kann: jede Antwort ist eine Meldung.
    yield "claude falsch feld", aufruf("eintrag_aendern", aenderungen=[
        {"pfad": "/gibt_es_nicht", "wert": 1}], **platte)
    yield "claude falsch eintrag", aufruf("eintrag_loeschen", eintrag="gibt es nicht",
                                          app="querschnitte")
    yield "claude falsch projekt", aufruf("projekt_waehlen", name="gibt es nicht")
    yield "claude falsch art", aufruf("felder", art="gibt_es_nicht")
    yield "claude falsch eingabe", aufruf("eintraege", app=7)


def _programm() -> Iterator[Anfrage]:
    """
    Was die Einstellungen des Programms zeigen (opencivil/programm/
    einstellungen.py): die Einrichtung und die Aktualisierung eines Pakets
    in einem leeren Ordner, dazu die Sätze, wo es aus dem Quellcode läuft.
    Kein Netz: der Stand sagt nur, was das Programm schon weiss.
    """
    import tempfile

    from opencivil.core.sprache import auf
    from opencivil.programm.aktualisieren import Aktualisierung
    from opencivil.programm.einrichtung import Einrichtung
    from opencivil.programm.menue import MENUEDATEI, LinuxMenue
    from opencivil.programm.paketordner import MCP_STARTER, PROGRAMM, START, STARTER

    def stand(teil: str) -> Callable[[str], Any]:
        def rufen(sprache: str) -> Any:
            with tempfile.TemporaryDirectory() as ordner:
                o = Path(ordner)
                paket = o / "OpenCivil"
                (paket / PROGRAMM / "1.0" / "opencivil").mkdir(parents=True)
                for name in (START, STARTER, MCP_STARTER):
                    (paket / name).write_text("", encoding="utf-8")
                claude = o / "Claude" / "claude_desktop_config.json"
                claude.parent.mkdir()
                if teil == "einrichtung":
                    gebaut: Any = Einrichtung(paket, LinuxMenue(o / MENUEDATEI), claude,
                                              o / "einstellungen.json")
                else:
                    gebaut = Aktualisierung(paket, o / "einstellungen.json", o / "zustand.json",
                                            laeuft="1.0")
                daten = auf(gebaut.stand(), sprache)
            # Die Pfade des Ordners sagen nichts über die Sprache.
            return json.loads(json.dumps(daten, ensure_ascii=False).replace(ordner, ""))
        return rufen

    yield "programm einrichtung", stand("einrichtung")
    yield "programm aktualisierung", stand("aktualisierung")
    yield "programm ohne paket", lambda sprache: auf(
        [Einrichtung.OHNE_PAKET, Aktualisierung.OHNE_PAKET], sprache)


def anfragen() -> Iterator[Anfrage]:
    """Jede Anfrage der Probe, mit ihrem Aufruf je Sprache."""
    from opencivil.projekt import Projekt

    yield "katalog", _dienst("katalog", "{}")
    yield "beispiel", _dienst("beispiel", "{}")
    for name, projekt in (("startbeispiel", Projekt.beispiel()),
                          ("jeder nachweis", Projekt.jeder_nachweis())):
        rumpf = json.dumps({"projekt": projekt.als_dict()})
        yield f"rechnen {name}", _dienst("rechnen", rumpf)
        yield f"bericht {name}", _dienst("bericht", rumpf)
    yield from _claude()
    yield from _programm()


#: Was nur in der Prüfsprache läuft: der Bericht mit jedem Nachweis braucht
#: je Sprache 18 s. Die Rechnung kommt in der nächsten Sprache aus dem
#: Zwischenspeicher -- darum fragt die Probe je Anfrage alle Sprachen
#: nacheinander, nicht je Sprache alle Anfragen: ein anderes Projekt
#: dazwischen räumte ihn.
NUR_GEPRUEFT = frozenset({"bericht jeder nachweis"})


@contextmanager
def rueckfaelle_gezaehlt() -> Iterator[List[Tuple[str, str]]]:
    """Solange offen, je Rückfall auf das Deutsche die Sprache und die übersetzte Vorlage."""
    gefunden: List[Tuple[str, str]] = []
    setzen = _text._setzen

    def gezaehlt(vorlage: str, werte: Any, sprache: str, grammatik: str) -> str:
        try:
            return setzen(vorlage, werte, sprache, grammatik)
        except (TypeError, ValueError):
            gefunden.append((sprache, vorlage))
            raise

    _text._setzen = gezaehlt
    try:
        yield gefunden
    finally:
        _text._setzen = setzen


@dataclass
class Probe:
    """Was die Probe fand."""

    deutsch: Dict[str, Dict[str, List[str]]]
    """Je Anfrage und Teil (:data:`TEILE`) die deutschen Zeilen in «xx», ausserhalb von ‹…›."""

    rueckfaelle: List[Tuple[str, str]]
    """Je Rückfall auf das Deutsche die Sprache und die übersetzte Vorlage, einmal."""

    schluessel: Counter = field(default_factory=Counter)
    """Je Schlüssel und Zeile der Herleitung, Zahlen als «#», wie oft sie vorkommt."""

    def zahlen(self) -> Dict[str, Dict[str, int]]:
        """Je Anfrage und Teil die Zahl der Zeilen."""
        return {name: {teil: len(z) for teil, z in je.items()} for name, je in self.deutsch.items()}

    def summe(self, teil: str) -> int:
        """Wie viele Zeilen ein Teil in allen Anfragen hat."""
        return sum(len(je[teil]) for je in self.deutsch.values())


def eigennamen() -> tuple:
    """
    Namen, die in jeder Sprache gleich bleiben, ohne dass sie ein Benutzer
    schrieb: eine Sorte, wie die Norm sie nennt (SIA 269/2:2011, Tabelle 8),
    und die Titel der Unterlagen der Hersteller.
    """
    from opencivil.mauerwerk.produkte import QUELLEN
    return ("Stahl II", *QUELLEN.values())


#: Was die Probe Claude falsch fragt (:func:`_claude`): ihre eigene Eingabe,
#: die in der Antwort wiederkehrt.
ERFUNDEN = ("gibt es nicht", "gibt_es_nicht")


@lru_cache(maxsize=None)
def schnittstelle() -> tuple:
    """
    Die Namen der Schnittstelle für Claude, die in jeder Sprache gleich sind,
    weil Claude sie so schreiben muss: die Listen der Apps («querschnitte»),
    die Namen ihrer Felder («querschnitt») und die Arten der Materialien
    («betonstahl»); dazu der Ordner des Programms im Befehl der Einrichtung.
    Wie die Schlüssel im gespeicherten Projekt sind sie Namen, keine Sätze.
    """
    from opencivil.material.arten import MATERIALARTEN
    from opencivil.mcp.sitzung import LISTEN
    from opencivil.projekt.feldkatalog import katalogname
    return (*LISTEN, *(katalogname(k) for k in LISTEN.values()), *MATERIALARTEN, "OpenCivil")


#: Eine Zahl in einer Zeile -- für die Arbeitsliste zählt «Lage 3» wie «Lage 4».
_ZAHL = re.compile(r"\d+(?:\.\d+)?")


def probe(nur: str = "") -> Probe:
    """
    Fragt jede Anfrage in der Prüfsprache und, wo es sich lohnt, in jeder
    Übersetzung -- mit ``nur`` die Anfragen, deren Name so beginnt.
    """
    from opencivil.projekt import Projekt
    from opencivil.projekt.projekt import SANDBOX
    # Die Sandbox heisst in jedem Projekt so, als gespeicherter Name.
    texte = tuple(sorted({*gespeichert(Projekt.neu(), Projekt.beispiel(), Projekt.jeder_nachweis()),
                          SANDBOX, *eigennamen(), *schnittstelle(), *ERFUNDEN},
                         key=lambda t: (-len(t), t)))
    deutsch = {}
    schluessel: Counter = Counter()
    with rueckfaelle_gezaehlt() as gefunden:
        for name, rufen in anfragen():
            if not name.startswith(nur):
                continue
            deutsch[name] = {teil: [] for teil in TEILE}
            for teil, wo, zeile in deutsche_zeilen(
                    rufen(PRUEFSPRACHE), texte=texte,
                    herleitung=name.startswith(("bericht ", "claude herleitung"))):
                deutsch[name][teil].append(zeile)
                if teil == TEILE[1]:
                    schluessel[wo, _ZAHL.sub("#", zeile)] += 1
            if name not in NUR_GEPRUEFT:
                for sprache in UEBERSETZT:
                    rufen(sprache)
    return Probe(deutsch, sorted(set(gefunden)), schluessel)


def main(argumente: Optional[List[str]] = None) -> int:
    teile = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    teile.add_argument("--zeigen", nargs="?", const="oberflaeche", choices=TEILE,
                       help="die deutschen Zeilen selbst: die der Oberfläche je Anfrage, "
                            "mit «herleitung» die der Herleitung ohne Wiederholungen, "
                            "mit Schlüssel und wie oft")
    teile.add_argument("--nur", default="", metavar="ANFRAGE",
                       help="nur die Anfragen, deren Name so beginnt, etwa «rechnen»")
    a = teile.parse_args(argumente)
    gefunden = probe(a.nur)
    print(f"{'Oberfläche':>10}  {'Herleitung':>10}")
    for name, je in gefunden.deutsch.items():
        print(f"{len(je[TEILE[0]]):10d}  {len(je[TEILE[1]]):10d}  {name}")
        if a.zeigen == TEILE[0]:
            for zeile in je[TEILE[0]]:
                print(f"        {zeile[:110]}")
    if a.zeigen == TEILE[1]:
        for (wo, zeile), wie_oft in gefunden.schluessel.most_common():
            print(f"{wie_oft:6d}  {wo:10.10}  {zeile[:110]}")
    print(f"{gefunden.summe(TEILE[0]):10d}  {gefunden.summe(TEILE[1]):10d}  zusammen")
    for sprache, vorlage in gefunden.rueckfaelle:
        print(f"Rückfall in {sprache}: {vorlage}")
    return 1 if gefunden.rueckfaelle else 0


if __name__ == "__main__":
    sys.exit(main())
