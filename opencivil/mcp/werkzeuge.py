"""
opencivil/mcp/werkzeuge.py -- was eine KI mit dem Werkzeug tun kann, und mit welchen Angaben.

Jedes Werkzeug ist eine Funktion mit Titel, Beschreibung und Eingaben
(:func:`werkzeug`). Was es annimmt, sagt seine Unterschrift: ein Argument
ohne Vorgabe ist Pflicht, und die Eingaben muessen in Namen und Folge zu ihr
passen -- so laufen Beschreibung und Funktion nicht auseinander. Jedes gibt
Text zurueck. Was es nicht kann, meldet es als Fehler des Werkzeugs
(``isError``), mit dem Satz des Kerns; ein Werkzeug, das aendert, aendert
dann nichts (:meth:`~opencivil.mcp.sitzung.Sitzung.aendern`).
"""

from __future__ import annotations

import inspect
import json
import traceback
from dataclasses import dataclass
from typing import Any, Callable, Dict, Mapping, Tuple

from opencivil.core.sprache import T, auf, meldung_von, verbunden
from opencivil.material.arten import MATERIALARTEN
from opencivil.material.beton import ERSTER_BETON
from opencivil.material.betonstahl import ERSTER_STAHL
from opencivil.mcp import ausgabe, zeiger
from opencivil.mcp.sitzung import (
    BAUTEILLISTEN, LISTEN, Geaendert, Sitzung, Werkzeugfehler, dateipfad, datei_form, liste_von,
    schreiben, unbekannt,
)
from opencivil.projekt import ProjektFehler
from opencivil.projekt.datei import DateiFehler
from opencivil.projekt.feldkatalog import eintragsklassen, feldangaben, feldtypen, katalogname
from opencivil.projekt.meldung import ort_von
from opencivil.projekt.projekt import APPLISTEN, Projekt


@dataclass(frozen=True)
class Werkzeug:
    """Ein Werkzeug, wie ``tools/list`` es nennt und ``tools/call`` es ruft."""

    name: str
    titel: str
    beschreibung: str
    eingaben: Mapping[str, Mapping[str, Any]]
    pflicht: Tuple[str, ...]
    lesend: bool
    """Ob es nur liest -- dann aendert es weder die Mappe noch eine Datei."""

    tun: Callable[..., str]

    def verzeichnis(self) -> Dict[str, Any]:
        """Wie ``tools/list`` es nennt, mit dem JSON-Schema seiner Eingaben."""
        return {
            "name": self.name, "title": self.titel, "description": self.beschreibung,
            "inputSchema": {"type": "object", "properties": dict(self.eingaben),
                            "required": list(self.pflicht), "additionalProperties": False},
            "annotations": {"readOnlyHint": self.lesend, "openWorldHint": False},
        }

    def aufrufen(self, sitzung: Sitzung, argumente: Any) -> Dict[str, Any]:
        """
        ``tools/call``: sein Ergebnis als Text in der Sprache der Sitzung -- ein
        Fehler mit ``isError``, wie MCP es will.
        """
        try:
            _pruefen(self, argumente)
            return _ergebnis(auf(self.tun(sitzung, **argumente), sitzung.sprache))
        except (Werkzeugfehler, ProjektFehler, DateiFehler) as fehler:
            return _ergebnis(auf(meldung_von(fehler), sitzung.sprache), fehler=True)
        except Exception as fehler:  # noqa: BLE001 -- wie dienst.bearbeite: nichts bricht stumm
            traceback.print_exc()
            return _ergebnis(auf(T("Unerwarteter Fehler in {werkzeug}: {art}: {text}",
                                   werkzeug=self.name, art=type(fehler).__name__,
                                   text=meldung_von(fehler)), sitzung.sprache), fehler=True)


#: Die Werkzeuge unter ihrem Namen, in der Folge, in der ``tools/list`` sie nennt.
WERKZEUGE: Dict[str, Werkzeug] = {}


def werkzeug(titel: str, beschreibung: str, *, lesend: bool = False,
             **eingaben: Mapping[str, Any]) -> Callable[[Callable[..., str]], Callable[..., str]]:
    """
    Traegt die Funktion darunter als Werkzeug ein, unter ihrem Namen. Ihr
    erstes Argument ist die Sitzung; die uebrigen sind die ``eingaben``, je
    mit ihrem JSON-Schema, in derselben Folge.
    """
    def eintragen(tun: Callable[..., str]) -> Callable[..., str]:
        parameter = list(inspect.signature(tun).parameters.values())[1:]
        if [p.name for p in parameter] != list(eingaben):
            raise TypeError(f"{tun.__name__}: die Eingaben {list(eingaben)} passen nicht zur "
                            f"Unterschrift {[p.name for p in parameter]}.")
        pflicht = tuple(p.name for p in parameter if p.default is inspect.Parameter.empty)
        WERKZEUGE[tun.__name__] = Werkzeug(tun.__name__, titel, beschreibung, eingaben, pflicht,
                                           lesend, tun)
        return tun
    return eintragen


def _text(beschreibung: str, **mehr: Any) -> Dict[str, Any]:
    return {"type": "string", "description": beschreibung, **mehr}


def _ja_nein(beschreibung: str) -> Dict[str, Any]:
    return {"type": "boolean", "description": beschreibung}


EINTRAG = _text("Name oder Kennung des Eintrags, wie eintraege sie nennt – «Decke über EG» "
                "oder «q3».")
APP = _text("Die App, wenn der Name in mehreren steht wie «Sandbox»: ihre Liste "
            "(«querschnitte») oder der Name ihrer Einträge («Platte») – arten nennt alle.")
DATEI = _text("Pfad der Projektdatei (.json), absolut oder vom Arbeitsverzeichnis aus.")
VERWERFEN = _ja_nein("true: Änderungen der offenen Mappe, die noch nicht gespeichert sind, "
                     "verwerfen.")
UEBERSCHREIBEN = _ja_nein("true: eine Datei, die es dort schon gibt, überschreiben.")
AUSGABE = _text("In diese Datei schreiben, statt den Text zurückzugeben.")


# ===========================================================================
# Datei und Projekte
# ===========================================================================


@werkzeug("Projektdatei öffnen",
          "Öffnet eine Projektdatei (eine Mappe mit einem oder mehreren Projekten) wie «Öffnen» "
          "der Seite: geprüft, mit den Sandboxen, wie gespeichert. Eine Datei aus einer älteren "
          "Fassung bringt es in die heutige Form und sagt, was es dabei angepasst hat. Danach ist "
          "das erste Projekt gewählt; in ihm arbeiten alle anderen Werkzeuge.",
          pfad=DATEI, verwerfen=VERWERFEN)
def datei_oeffnen(sitzung: Sitzung, pfad: str, verwerfen: bool = False) -> str:
    angepasst = sitzung.oeffnen(pfad, verwerfen=verwerfen)
    geoeffnet = T("Geöffnet. {ueberblick}", ueberblick=ausgabe.ueberblick(sitzung))
    if not angepasst:
        return geoeffnet
    return verbunden((geoeffnet, ausgabe.angepasst(angepasst)), "\n\n")


@werkzeug("Neue Projektdatei",
          f"Eine neue Mappe mit einem Projekt «Projekt 1» – mit {ERSTER_BETON} und {ERSTER_STAHL} "
          f"und einer Sandbox je App, noch ohne Datei: datei_speichern mit pfad schreibt sie.",
          verwerfen=VERWERFEN)
def datei_neu(sitzung: Sitzung, verwerfen: bool = False) -> str:
    sitzung.neu(verwerfen=verwerfen)
    return T("Neu angelegt. {ueberblick}", ueberblick=ausgabe.ueberblick(sitzung))


@werkzeug("Projektdatei speichern",
          "Schreibt die Mappe mit allen Projekten und ihren Sandboxen, wie «Speichern» der Seite "
          "– ohne pfad in die offene Datei. Steht dort eine Datei aus einer älteren Fassung, "
          "bleibt sie als Sicherung daneben.",
          pfad=_text("Wohin – ohne Angabe in die offene Datei."), ueberschreiben=UEBERSCHREIBEN)
def datei_speichern(sitzung: Sitzung, pfad: str = "", ueberschreiben: bool = False) -> str:
    ziel, sicherung = sitzung.speichern(pfad, ueberschreiben=ueberschreiben)
    if sicherung:
        return T("Gespeichert: {ziel}. Die Datei, die dort stand, stammt aus einer älteren "
                 "Fassung; sie bleibt als Sicherung: {sicherung}.", ziel=ziel, sicherung=sicherung)
    return T("Gespeichert: {ziel}.", ziel=ziel)


@werkzeug("Projekte", "Die Projekte der Mappe und welches gewählt ist.", lesend=True)
def projekte(sitzung: Sitzung) -> str:
    return ausgabe.ueberblick(sitzung)


@werkzeug("Projekt wählen", "Wählt ein Projekt der Mappe – in ihm arbeiten danach alle "
          "anderen Werkzeuge.", name=_text("Der Name des Projekts."))
def projekt_waehlen(sitzung: Sitzung, name: str) -> str:
    sitzung.waehlen(name)
    return ausgabe.eintraege(sitzung, LISTEN)


@werkzeug("Projekt anlegen",
          f"Ein neues Projekt hinter den anderen, gleich gewählt – wie «+» der Projektreihe: mit "
          f"{ERSTER_BETON}, {ERSTER_STAHL} und einer Sandbox je App.",
          name=_text("Sein Name – ohne Angabe «Projekt 2» oder die nächste freie Nummer."))
def projekt_anlegen(sitzung: Sitzung, name: str = "") -> str:
    sitzung.projekt_anlegen(name)
    return verbunden((T("Angelegt und gewählt."), ausgabe.eintraege(sitzung, LISTEN)), "\n\n")


# ===========================================================================
# Was es gibt
# ===========================================================================


@werkzeug("Apps", "Die Apps, je mit ihrer Liste – so heisst «app» in den anderen Werkzeugen – "
          "und dem Namen ihrer Felder für felder; dazu die Sorten der Materialien. Braucht keine "
          "offene Datei.", lesend=True)
def arten(sitzung: Sitzung) -> str:
    return ausgabe.arten()


@werkzeug("Felder",
          "Was eine Art von Eintrag hält, je Feld: «art» (zahl, ganz, text, ja/nein, wahl mit "
          "ihren Werten, eintrag, liste oder zuordnung), «leer», wo auch nichts stehen darf, "
          "Einheit und Grenzen; dazu unter «neu», wie ein neuer aussieht. Elemente darin – "
          "Lastfälle, Lagen, Schichten – mit dem Namen, den «klasse» nennt.",
          lesend=True,
          art=_text("Eine App – ihre Liste («querschnitte») oder der Name ihrer Einträge "
                    "(«Platte») – oder eine Klasse, wie «klasse» sie nennt («kombination»)."))
def felder(sitzung: Sitzung, art: str) -> str:
    klasse = _klasse(art)
    angaben = feldangaben(klasse)
    beschrieben = {name: {**typ, **angaben.get(name, {})} for name, typ in feldtypen(klasse).items()}
    daten = {"klasse": katalogname(klasse), "felder": beschrieben,
             "neu": datei_form(klasse.frisch((), sitzung.sprache))}
    # Erst übersetzen, dann zu Text: json.dumps machte aus jedem Satz deutschen Text.
    return json.dumps(auf(daten, sitzung.sprache), ensure_ascii=False, indent=1)


def _klasse(art: str) -> type:
    """Die Klasse von Eintraegen, die ``art`` nennt -- ueber ihren Namen im Katalog oder ihre App."""
    nach_namen = eintragsklassen(Projekt)
    if art in nach_namen:
        return nach_namen[art]
    try:
        return LISTEN[liste_von(art)]
    except Werkzeugfehler:
        raise Werkzeugfehler(unbekannt(T("Eine Art «{art}» gibt es nicht – gemeint ist eine App "
                                         "(arten) oder eine Klasse, wie felder sie unter "
                                         "«klasse» nennt.", art=art),
                                       art, [*nach_namen, *LISTEN])) from None


@werkzeug("Einträge",
          "Die Einträge des gewählten Projekts je App, mit Kennung. Die Sandbox jeder App ist zum "
          "Ausprobieren: sie kommt nicht in den Bericht und lässt sich nicht löschen, nur "
          "zurücksetzen.",
          lesend=True, app=_text("Nur diese App – ohne Angabe alle."))
def eintraege(sitzung: Sitzung, app: str = "") -> str:
    return ausgabe.eintraege(sitzung, [liste_von(app)] if app else LISTEN)


# ===========================================================================
# Eintraege
# ===========================================================================


@werkzeug("Eintrag lesen",
          "Ein Eintrag, wie er in der Projektdatei steht, als JSON – die Form, die eintrag_setzen "
          "nimmt und in die die Pfade von eintrag_aendern zeigen.",
          lesend=True, eintrag=EINTRAG, app=APP)
def eintrag_lesen(sitzung: Sitzung, eintrag: str, app: str = "") -> str:
    return json.dumps(datei_form(sitzung.finden(eintrag, app).eintrag), ensure_ascii=False, indent=1)


@werkzeug("Eintrag setzen",
          "Ersetzt einen Eintrag ganz durch inhalt, in der Form von eintrag_lesen. Der Kern liest "
          "ihn wie eine Datei; was er nicht lesen kann, ändert nichts, und seine Meldung kommt "
          "zurück. Die Kennung bleibt. Elemente darin – Lastfälle, Knoten – tragen eigene "
          "Kennungen, und eine gelöschte kommt nie wieder.",
          eintrag=EINTRAG, inhalt={"type": "object", "description": "Der ganze Eintrag."}, app=APP)
def eintrag_setzen(sitzung: Sitzung, eintrag: str, inhalt: Dict[str, Any], app: str = "") -> str:
    return _gemeldet(T("Ersetzt"), sitzung.ersetzen(eintrag, app, lambda _alt: inhalt))


@werkzeug("Eintrag ändern",
          "Ändert Felder eines Eintrags über Pfade in seine Form von eintrag_lesen: «/h», "
          "«/lastfaelle/0/M_Ed»; «-» am Ende einer Liste hängt an. Die Änderungen gelten alle "
          "zusammen oder keine. Der Kern prüft sie sofort; was er nicht lesen kann, ändert "
          "nichts, und seine Meldung kommt zurück.",
          eintrag=EINTRAG,
          aenderungen={
              "type": "array", "description": "Die Änderungen, der Reihe nach.",
              "items": {"type": "object", "additionalProperties": False, "required": ["pfad"],
                        "properties": {
                            "pfad": _text("Wohin, nach RFC 6901: «/h», «/lastfaelle/0/M_Ed», "
                                          "«/lastfaelle/-» hängt an; «» ist der ganze Eintrag."),
                            "wert": {"description": "Der neue Wert – Zahl, Text, true/false, "
                                                    "Liste oder Objekt."},
                            "entfernen": _ja_nein("true statt wert: aus der Liste nehmen, ein "
                                                  "Feld auf seine Vorgabe zurück."),
                        }},
          },
          app=APP)
def eintrag_aendern(sitzung: Sitzung, eintrag: str, aenderungen: list, app: str = "") -> str:
    return _gemeldet(T("Geändert"), sitzung.ersetzen(eintrag, app,
                                                  lambda roh: zeiger.anwenden(roh, aenderungen)))


@werkzeug("Eintrag anlegen",
          "«+» einer App: ein neuer Eintrag nach der Vorlage des Kerns, am Ende der Liste, mit dem "
          "ersten Material jeder Art, das er nimmt. Er heisst wie in der Seite – «Platte 1» – "
          "oder name.",
          app=_text("Die App: ihre Liste («querschnitte») oder der Name ihrer Einträge "
                    "(«Platte»). Materialien legt material_anlegen an."),
          name=_text("Sein Name – ohne Angabe der nächste freie, «Platte 2»."))
def eintrag_anlegen(sitzung: Sitzung, app: str, name: str = "") -> str:
    liste = liste_von(app)
    if liste not in APPLISTEN:
        raise Werkzeugfehler(T("Ein Material legt material_anlegen an – mit Art und Sorte."))

    def tun(projekt: Any) -> Any:
        neu = projekt.eintrag_anlegen(liste, sitzung.sprache)
        if name:
            neu.name = name
        return neu

    return _gemeldet(T("Angelegt"), sitzung.aendern(tun))


@werkzeug("Material anlegen",
          "«+ Material»: eine Normsorte, wie sie ist – oder mit eigen ein eigenes Material mit ihr "
          "als Vorlage, dessen Kennwerte sich ändern lassen.",
          art=_text("Die Art des Materials.", enum=list(MATERIALARTEN)),
          sorte=_text("Die Sorte – «C30/37», «B500B», «S355»; arten nennt alle."),
          eigen=_ja_nein("true: ein eigenes Material nach der Sorte."))
def material_anlegen(sitzung: Sitzung, art: str, sorte: str, eigen: bool = False) -> str:
    return _gemeldet(T("Angelegt"), sitzung.aendern(
        lambda projekt: projekt.material_anlegen(art, sorte, eigen=eigen)))


@werkzeug("Eintrag kopieren",
          "⧉: eine Kopie gleich hinter dem Original, alles wie dort – «Decke (Kopie)». Die Kopie "
          "der Sandbox ist ein gewöhnlicher Eintrag und heisst wie ein neuer, die eines Materials "
          "ist ein eigenes Material: «BE2».",
          eintrag=EINTRAG, app=APP)
def eintrag_kopieren(sitzung: Sitzung, eintrag: str, app: str = "") -> str:
    kennung = sitzung.finden(eintrag, app).eintrag.kennung
    return _gemeldet(T("Kopiert"), sitzung.aendern(
        lambda projekt: projekt.eintrag_kopieren(kennung, sitzung.sprache)))


@werkzeug("Eintrag löschen",
          "×: ein Eintrag oder ein Material geht – nicht die Sandbox, und nicht, solange ein "
          "Bauteil darauf zeigt; die Meldung nennt es dann.",
          eintrag=EINTRAG, app=APP)
def eintrag_loeschen(sitzung: Sitzung, eintrag: str, app: str = "") -> str:
    kennung = sitzung.finden(eintrag, app).eintrag.kennung
    weg = sitzung.aendern(lambda projekt: projekt.eintrag_loeschen(kennung)).eintrag
    return T("Gelöscht: {ort} ({kennung}).", ort=ort_von(weg), kennung=weg.kennung)


@werkzeug("Sandbox zurücksetzen",
          "↺: die Sandbox einer App beginnt neu, nach der Vorlage und mit dem ersten Material "
          "jeder Art. Wer auf sie zeigt, zeigt weiter auf sie.",
          app=_text("Die App: ihre Liste («querschnitte») oder der Name ihrer Einträge "
                    "(«Platte»)."))
def sandbox_zuruecksetzen(sitzung: Sitzung, app: str) -> str:
    liste = liste_von(app)
    return _gemeldet(T("Zurückgesetzt"), sitzung.aendern(
        lambda projekt: projekt.sandbox_zuruecksetzen(liste, sitzung.sprache)))


def _gemeldet(was: str, geaendert: Geaendert) -> str:
    """Was eine Aenderung zurueckgibt: den Eintrag und, in den Worten des Kerns, was ihm fehlt."""
    e = geaendert.eintrag
    zeilen = [T("{was}: {ort} ({kennung}).", was=was, ort=ort_von(e), kennung=e.kennung),
              *(verbunden(("-", h)) for h in geaendert.hinweise)]
    if geaendert.projektfehler:
        zeilen.append(T("Das Projekt rechnet weiterhin nicht: {fehler}",
                        fehler=geaendert.projektfehler))
    return verbunden(zeilen, "\n")


# ===========================================================================
# Rechnen und Bericht
# ===========================================================================


@werkzeug("Rechnen",
          "Rechnet das gewählte Projekt – ohne die Sandboxen, wie der Bericht – oder mit eintrag "
          "nur dieses Bauteil, auch eine Sandbox. Zurück kommt je Bauteil die Tabelle seiner "
          "Nachweise mit dem Erfüllungsgrad, wie die Zusammenfassung der Seite, und was der Kern "
          "dazu sagt – auch, was noch fehlt.",
          lesend=True, eintrag=_text("Nur dieses Bauteil, Name oder Kennung – ohne Angabe alle."),
          app=APP)
def rechnen(sitzung: Sitzung, eintrag: str = "", app: str = "") -> str:
    kennung = _bauteil(sitzung, eintrag, app) if eintrag else ""
    gerechnet = sitzung.projekt.nur(kennung) if kennung else sitzung.projekt.ohne_sandboxen()
    daten = sitzung.dienst("rechnen", {"projekt": gerechnet.als_dict()})
    return ausgabe.rechnung(daten, gerechnet, nur=kennung)


@werkzeug("Herleitung",
          "Die Herleitung eines Bauteils als Markdown mit LaTeX, wie die rechte Spalte der Seite – "
          "mit seinen Materialien und den Bauteilen, deren Querschnitt es nimmt. Sie ist lang: "
          "mit pfad in eine Datei.",
          eintrag=EINTRAG, app=APP, pfad=AUSGABE, ueberschreiben=UEBERSCHREIBEN)
def herleitung(sitzung: Sitzung, eintrag: str, app: str = "", pfad: str = "",
               ueberschreiben: bool = False) -> str:
    rumpf = {"projekt": sitzung.projekt.als_dict(), "nur": _bauteil(sitzung, eintrag, app)}
    return _ausgeben(sitzung.dienst("bericht", rumpf)["markdown"], pfad, ueberschreiben)


@werkzeug("Bericht",
          "Der Bericht des gewählten Projekts, ohne die Sandboxen – als Markdown oder als "
          "LaTeX-Dokument, wie «Bericht» der Seite. Er ist lang: mit pfad in eine Datei.",
          als=_text("markdown oder latex.", enum=["markdown", "latex"]),
          pfad=AUSGABE, ueberschreiben=UEBERSCHREIBEN)
def bericht(sitzung: Sitzung, als: str = "markdown", pfad: str = "",
            ueberschreiben: bool = False) -> str:
    daten = sitzung.dienst("bericht", {"projekt": sitzung.projekt.als_dict()})
    return _ausgeben(daten["tex" if als == "latex" else "markdown"], pfad, ueberschreiben)


def _bauteil(sitzung: Sitzung, eintrag: str, app: str) -> str:
    """Die Kennung des Bauteils, das ``eintrag`` nennt -- ein Material oder Skript rechnet nicht fuer sich."""
    fund = sitzung.finden(eintrag, app)
    if fund.liste not in BAUTEILLISTEN:
        raise Werkzeugfehler(
            T("{ort} rechnet nicht für sich: ein Material rechnet in den Bauteilen, die es "
              "nehmen.", ort=ort_von(fund.eintrag)) if fund.liste == "materialien" else
            T("{ort} rechnet nicht für sich: ein Skript läuft in der Konsole der Seite, nicht "
              "hier.", ort=ort_von(fund.eintrag)))
    return fund.eintrag.kennung


def _ausgeben(text: str, pfad: str, ueberschreiben: bool) -> str:
    """``text`` zurueck -- oder mit ``pfad`` in diese Datei, und zurueck, wohin."""
    if not pfad:
        return text
    ziel = dateipfad(pfad)
    schreiben(ziel, text, ueberschreiben=ueberschreiben)
    return T("Geschrieben: {ziel} ({n} Zeichen).", ziel=ziel, n=len(text))


# ===========================================================================
# Pruefen der Argumente
# ===========================================================================


#: Je Typ des JSON-Schemas, was ihn in Python traegt, und wie er in einer Meldung heisst.
_TYPEN = {"string": (str, T("Text")), "boolean": (bool, T("true oder false")),
          "integer": (int, T("eine ganze Zahl")), "number": ((int, float), T("eine Zahl")),
          "array": (list, T("eine Liste")), "object": (dict, T("ein Objekt"))}


def _pruefen(w: Werkzeug, argumente: Any) -> None:
    """Die Argumente gegen die Eingaben des Werkzeugs -- vor dem Aufruf, mit Satz statt Ausnahme."""
    if not isinstance(argumente, dict):
        raise Werkzeugfehler(T("Die Argumente von {werkzeug} sind ein JSON-Objekt, nicht "
                               "{argumente}.", werkzeug=w.name,
                               argumente=json.dumps(argumente, ensure_ascii=False)[:60]))
    _wert_pruefen({"type": "object", "properties": w.eingaben, "required": w.pflicht},
                  argumente, w.name)


def _wert_pruefen(schema: Mapping[str, Any], wert: Any, wo: str) -> None:
    typ = schema.get("type")
    if typ is not None:
        traeger, wort = _TYPEN[typ]
        if not isinstance(wert, traeger) or (isinstance(wert, bool) and typ != "boolean"):
            raise Werkzeugfehler(T("{wo} ist {wort}, nicht {wert}.", wo=wo, wort=wort,
                                   wert=json.dumps(wert, ensure_ascii=False)[:60]))
    if "enum" in schema and wert not in schema["enum"]:
        raise Werkzeugfehler(T("{wo} ist eines von {werte}, nicht «{wert}».", wo=wo,
                               werte=", ".join(schema["enum"]), wert=wert))
    if typ == "array":
        for i, teil in enumerate(wert):
            _wert_pruefen(schema["items"], teil, T("{wo} Nr. {i}", wo=wo, i=i))
    if typ == "object" and "properties" in schema:
        bekannt = schema["properties"]
        for name in wert:
            if name not in bekannt:
                raise Werkzeugfehler(verbunden((
                    unbekannt(T("{wo}: ein Argument «{name}» gibt es nicht.", wo=wo, name=name),
                              name, bekannt),
                    T("Möglich sind: {namen}.", namen=", ".join(bekannt)) if bekannt else
                    T("Möglich sind: keine."))))
        for name in schema.get("required", ()):
            if name not in wert:
                # Die Beschreibung der Eingabe bleibt deutsch, wie alle Beschreibungen der
                # Werkzeuge: Claude liest sie so auch in tools/list.
                raise Werkzeugfehler(T("{wo}: es fehlt «{name}» – {beschreibung}", wo=wo, name=name,
                                       beschreibung=bekannt[name]["description"]))
        for name, teil in wert.items():
            _wert_pruefen(bekannt[name], teil, f"«{name}»")


def _ergebnis(text: str, *, fehler: bool = False) -> Dict[str, Any]:
    return {"content": [{"type": "text", "text": text}], "isError": fehler}
