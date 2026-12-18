"""
opencivil/mcp/ausgabe.py -- was die Werkzeuge als Text zurueckgeben.

Kurz und in Markdown: eine KI liest es, und ein Mensch, der mitliest, soll
es auch koennen. Die Rechnung kommt nicht als ganze Antwort des Dienstes --
beim Beispiel rund 870 kB --, sondern je Bauteil als seine Karten, wie die
Zusammenfassung der Seite sie zeigt, mit dem, was der Kern dazu sagt
(:func:`rechnung`).

Jeder Satz ist eine Vorlage, und Zeilen verbindet :func:`verbunden`: die
Antwort ist ein Satz, den das Werkzeug erst am Ende in die Sprache der
Sitzung bringt. Ein f-String oder ``join`` gäbe gewöhnlichen, deutschen
Text.
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Mapping, Sequence, Tuple

from opencivil.core.nachweis import Stand
from opencivil.core.sprache import T, verbunden
from opencivil.material.arten import MATERIALARTEN
from opencivil.mcp.sitzung import LISTEN, Sitzung, kennung_im_raum, name_von
from opencivil.projekt import Projekt
from opencivil.projekt.eintraege import MaterialEintrag
from opencivil.projekt.feldkatalog import katalogname
from opencivil.projekt.meldung import ort_von


def arten() -> str:
    """Die Apps: wie ``app`` sie nennt, wie ihre Felder heissen, und die Sorten der Materialien."""
    zeilen = [T("Die Apps – je mit ihrer Liste, so heisst «app» in den anderen Werkzeugen, und "
                "dem Namen ihrer Felder (felder):"), ""]
    for liste, klasse in LISTEN.items():
        zeilen.append(T("- {app}: Liste «{liste}», Felder «{felder}»", app=klasse.BEZEICHNUNG,
                        liste=liste, felder=katalogname(klasse)))
    zeilen += ["", T("Materialien legt material_anlegen an, je Art mit einer ihrer Sorten:")]
    zeilen += [verbunden((f"- {art}", T("({titel}): {sorten}", titel=a.titel,
                                        sorten=", ".join(a.anlegen))))
               for art, a in MATERIALARTEN.items()]
    return verbunden(zeilen, "\n")


def ueberblick(sitzung: Sitzung) -> str:
    """Die Mappe in einer Zeile: ihre Datei, ihre Projekte, welches gewaehlt ist."""
    mappe = sitzung.offen()
    datei = T("Datei {pfad}", pfad=sitzung.pfad) if sitzung.pfad else T("noch ohne Datei")
    if sitzung.ungespeichert:
        datei = T("{datei}, ungespeichert", datei=datei)
    projekte = verbunden([T("«{name}» (gewählt)", name=p.name) if i == sitzung.gewaehlt
                          else T("«{name}»", name=p.name)
                          for i, p in enumerate(mappe.projekte)], ", ")
    return T("Mappe: {datei}. {n} {n:Projekt|Projekte}: {projekte}.", datei=datei,
             n=len(mappe.projekte), projekte=projekte)


def angepasst(saetze: Sequence[str]) -> str:
    """
    Was das Oeffnen an einer Datei einer aelteren Datenfassung angepasst hat,
    je Satz eine Zeile -- leer, wo nichts; ein Absatz für sich. Gespeichert wird in der Form von
    heute; die alte Datei bleibt dabei als Sicherung.
    """
    if not saetze:
        return ""
    return verbunden([T("Die Datei stammt aus einer älteren Fassung. Beim Öffnen "
                                "angepasst – gespeichert wird in der heutigen Form, die alte "
                                "Datei bleibt dann als Sicherung:"),
                      *(verbunden(("-", satz)) for satz in saetze)], "\n")


def eintraege(sitzung: Sitzung, listen: Iterable[str]) -> str:
    """Je App die Eintraege des gewaehlten Projekts, mit Kennung -- die Sandbox heisst so."""
    projekt = sitzung.projekt
    gebunden = projekt.gebundene()
    zeilen = [T("Projekt «{name}»:", name=projekt.name)]
    for liste in listen:
        alle = [_eintrag(e) for e in getattr(projekt, liste)]
        # Was ein Fundament bindet, steht in keiner Liste: dahinter, mit dem Fundament.
        alle += [T("{name} ({kennung}, {herkunft}, nur lesen)", name=b.gebunden()[k].name,
                   kennung=k, herkunft=b.marke())
                 for k, b in gebunden.items() if b.gebunden()[k].liste == liste]
        zeilen.append(T("- {app} ({liste}): {eintraege}", app=LISTEN[liste].BEZEICHNUNG,
                        liste=liste, eintraege=verbunden(alle, ", ") if alle else T("noch keine")))
    return verbunden(zeilen, "\n")


def _eintrag(e: Any) -> str:
    if isinstance(e, MaterialEintrag):
        art = MATERIALARTEN[e.art].titel
        if e.eigenstaendig:
            return T("{name} ({kennung}, {art}, eigenes)", name=name_von(e), kennung=e.kennung,
                     art=art)
        return T("{name} ({kennung}, {art})", name=name_von(e), kennung=e.kennung, art=art)
    return f"{e.name} ({e.kennung})"


def rechnung(daten: Mapping[str, Any], projekt: Projekt, nur: str = "") -> str:
    """
    Was ``rechnen`` zurueckgibt: je Bauteil von ``projekt`` seine Karten aus
    der Antwort ``daten`` des Dienstes, dieselben wie auf der Seite und im
    Bericht (:func:`~opencivil.bericht.zusammenfassung.karten`), darunter
    seine Hinweise -- auch, was ihm fehlt. Mit ``nur`` dieses eine Bauteil,
    ein Fundament mit den Eintraegen, die es bindet: seine Tabelle zeigt
    deren Nachweise mit, und so zaehlt sie auch der Kopf (bis 2026-12-18
    stand dort «2 von 25 nicht erfüllt» über vier roten Zeilen).
    Ein Material nur, wo der Kern etwas zu ihm sagt: rechnet es nicht, sagt
    das Bauteil, das es nimmt, nur «warum, steht bei ihm». Bis 2026-12-11
    stand je Bauteil nur die Tabelle der Nachweise da, ohne Kennzahlen,
    Schubfluss und Produkte.
    """
    urteile = _je_eintrag(daten["urteile"])
    hinweise = _je_eintrag(daten["warnungen"])
    unfertig = {k for je_liste in daten["unfertige"].values() for k in je_liste}
    gezeigt = ([m for m in projekt.materialien if m.kennung in hinweise]
               + [e for e, zu in _mit_gebundenen(projekt, daten.get("gebunden", {}))
                  if not nur or nur in (e.kennung, zu)])
    alle = [u for e in gezeigt for u in urteile.get(e.kennung, ())]
    kopf = T("# Projekt «{name}» – {stand}", name=projekt.name, stand=_stand(alle))
    teile = [kopf if nur else
             verbunden((kopf, T("Ohne die Sandboxen gerechnet, wie der Bericht.")), "\n\n")]
    for e in gezeigt:
        teile.append(_bauteil(e, daten["zusammenfassungen"].get(e.kennung, []),
                              urteile.get(e.kennung, []), hinweise.get(e.kennung, []),
                              e.kennung in unfertig))
    fehlende = [verbunden(("-", f["beschreibung"], f"({f['id']})")) for f in daten["fehlende"]]
    if fehlende:
        teile.append(verbunden((T("## Es fehlen Eingaben"), verbunden(fehlende, "\n")), "\n\n"))
    return verbunden(teile, "\n\n")


def _mit_gebundenen(projekt: Projekt, gebunden: Mapping[str, Any]) -> List[Tuple[Any, str]]:
    """
    Die Bauteile des Projekts, hinter einem Fundament die Eintraege, die es
    bindet, wie die Rechnung sie gebaut hat (``gebunden`` der Antwort) --
    je mit der Kennung des Bauteils, zu dem sie gehoeren: ein freies zu
    sich selbst, ein gebundener zu seinem Fundament.
    """
    heraus: List[Tuple[Any, str]] = []
    for e in projekt.bauteile():
        heraus.append((e, e.kennung))
        heraus += [(LISTEN[g["liste"]].aus_dict(g["eintrag"]), e.kennung)
                   for g in gebunden.values() if g["von"]["kennung"] == e.kennung]
    return heraus


def _bauteil(e: Any, karten: List[dict], urteile: List[dict], hinweise: List[dict],
             unfertig: bool) -> str:
    """
    Ein Bauteil: sein Stand im Kopf, je Karte ihre Gleichungen und Tabellen
    in Markdown, wie im Bericht, darunter ihre Saetze -- auch, welcher
    Nachweis nicht erfuellt ist und warum: eine rote Zeile gibt es hier
    nicht. Zuletzt die Hinweise des Kerns zum Bauteil. Dass es keinen
    Nachweis gibt, sagt schon der Kopf, und warum, sagt ein Hinweis; der
    Satz der Karte stuende doppelt da.
    """
    stand = T("rechnet nicht") if unfertig else _stand(urteile)
    teile = [verbunden(("##", ort_von(e), f"({e.kennung})", "–", stand))]
    for karte in karten:
        teile += [b["markdown"].rstrip() for b in karte["bloecke"]]
        teile.append(_punkte(s["text"] for s in karte["saetze"] if s["art"] != "leer"))
    teile.append(_punkte(h["text"] for h in hinweise))
    return verbunden([t for t in teile if t], "\n\n")


def _punkte(texte: Iterable[str]) -> str:
    return verbunden([verbunden(("-", text)) for text in texte], "\n")


def _stand(urteile: List[dict]) -> str:
    """
    «3 Nachweise, alle erfüllt», «1 von 4 Nachweisen nicht erfüllt, 1 nicht
    geführt», «kein Nachweis» -- je Stand, der nicht aufgeht, seine Zahl
    mit seinem Wort (:class:`~opencivil.core.nachweis.Stand`).
    """
    if not urteile:
        return Stand.OHNE.wort
    staende = [Stand(u["stand"]) for u in urteile]
    gesamt, verfehlt, offen = len(staende), staende.count(Stand.VERFEHLT), staende.count(Stand.OFFEN)
    if verfehlt:
        teile = [T("{n} von {gesamt} {gesamt:Nachweis|Nachweisen} nicht erfüllt", n=verfehlt,
                   gesamt=gesamt)]
        if offen:
            teile.append(T("{n} nicht geführt", n=offen))
        return verbunden(teile, ", ")
    if offen:
        return T("{n} von {gesamt} {gesamt:Nachweis|Nachweisen} nicht geführt", n=offen,
                 gesamt=gesamt)
    if gesamt == 1:
        return T("1 Nachweis, erfüllt")
    return T("{n} Nachweise, alle erfüllt", n=gesamt)


def _je_eintrag(stuecke: Iterable[dict]) -> Dict[str, List[dict]]:
    """Urteile oder Hinweise nach dem Eintrag, dem ihr Namensraum gehoert (``raum``)."""
    je: Dict[str, List[dict]] = {}
    for stueck in stuecke:
        je.setdefault(kennung_im_raum(stueck["raum"]), []).append(stueck)
    return je
