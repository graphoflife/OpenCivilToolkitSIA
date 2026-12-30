"""
opencivil/web/verbindungsdaten.py -- was die Oberfläche von einer Verbindung zeichnet.

VERANTWORTUNG:
Die Sichten ihres Bilds (:mod:`opencivil.verbindungen.zeichnung`), in mm, und
die Legende darunter. Rechnet sie nicht -- ein Abstand ist zu klein, ein Stahl
fehlt --, kommt das Bild aus den eingegebenen Zahlen (:func:`trotzdem`): so
sieht man, welcher Abstand es ist.

Gerechnet wird hier nichts, was nicht der Kern schon weiss.
"""

from __future__ import annotations

from typing import Any, Callable, Dict, List, Optional

from opencivil.core.einheiten import KN, KNM, MM, MM2, groesstes
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T
from opencivil.core.wahl import stellungen
from opencivil.projekt import Aufbau
from opencivil.projekt.verbindung import VerbindungEintrag
from opencivil.projekt.verbindung_frei import startknoten
from opencivil.projekt.artteil import ROHRE
from opencivil.stahlprofile.formen import I_PROFIL, Bauart
from opencivil.stahlprofile.tabelle import PROFILREIHEN
from opencivil.stahlprofile.winkel import WINKEL
from opencivil.verbindungen.arten import (
    ARTEN, Paarung, gekreuzt, holzende, knotenblech, lochblech, nagelstoss, profilstoss, rahmenknoten, rohr,
    schlitzblech, stuetzenfuss, stuetzenstoss, vollgewinde, winkelanschluss,
)
from opencivil.verbindungen.arten.auflage import Auflage
from opencivil.verbindungen.arten.ankerplatte import Ankerplatte
from opencivil.verbindungen.arten.aussenbleche import Aussenbleche
from opencivil.verbindungen.arten.balkenschuh import Balkenschuh
from opencivil.verbindungen.arten.betonauflager import Betonauflager
from opencivil.verbindungen.arten.betonierfuge import Betonierfuge
from opencivil.verbindungen.arten.bewehrungsanschluss import Bewehrungsanschluss
from opencivil.verbindungen.arten.einspannung import Eingespannt
from opencivil.verbindungen.arten.freierknoten import FreierKnoten
from opencivil.verbindungen.arten.gekreuzt import Gekreuzt
from opencivil.verbindungen.arten.holzauflager import Holzauflager, Kerblage, Unterlage
from opencivil.verbindungen.arten.koecher import Koecherfuss
from opencivil.verbindungen.arten.konsole import Konsole
from opencivil.verbindungen.arten.laschenstoss import Laschenstoss
from opencivil.verbindungen.arten.fahnenblech import (
    Abstandswahl, Anschluss, Blechlage, Fahnenblech, Gelenk, Spalten,
)
from opencivil.verbindungen.arten.holzstuetze import Holzstuetze
from opencivil.verbindungen.arten.knotenblech import Knotenblech
from opencivil.verbindungen.arten.lochblech import Genagelt
from opencivil.verbindungen.arten.nagelstoss import Nagelstoss
from opencivil.verbindungen.arten.profilstoss import Traegerstoss
from opencivil.verbindungen.arten.rahmenknoten import Rahmenknoten
from opencivil.verbindungen.arten.stuetzenstoss import Stuetzenstoss
from opencivil.verbindungen.arten.schlitzblech import Schlitzblech
from opencivil.verbindungen.arten.schwelle import Schwelle
from opencivil.verbindungen.arten.versatz import Strebenversatz, Versatzform
from opencivil.verbindungen.arten.vollgewinde import Vollgewindeanschluss
from opencivil.verbindungen.arten.winkelverbinder import Winkelverbinder, Winkelzahl
from opencivil.verbindungen.arten.schwellebeton import SchwelleAufBeton
from opencivil.verbindungen.arten.stahlauflager import Stahlauflager
from opencivil.verbindungen.arten.rohr import Rohranschluss
from opencivil.verbindungen.arten.stahlknoten import Stahlknoten
from opencivil.verbindungen.arten.stirnplatte import Stirnplatte
from opencivil.verbindungen.arten.stuetzenfuss import Stuetzenfuss
from opencivil.verbindungen.arten.traegerende import Ausklinkung
from opencivil.verbindungen.arten.winkelanschluss import Winkelanschluss
from opencivil.verbindungen.bauteil import Verbindungsbefund
from opencivil.verbindungen.frei import fugen as freie_fugen
from opencivil.verbindungen.frei.teile import Kante, Teilart, Teilende
from opencivil.verbindungen.fuge import Fugenflaeche, Stabende, Stablage
from opencivil.verbindungen.holzfuss import Halt
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.hilfe import HILFE
from opencivil.verbindungen.koecher import Schalung
from opencivil.verbindungen.mittel.formteil import Datenblattwert
from opencivil.verbindungen.mittel.nagel import Bohrung, Drahtgroesse, Nagelart, Nagelgroesse
from opencivil.verbindungen.mittel.querdruck import Eindrueckung, Verfahren
from opencivil.verbindungen.mittel.anker import Verankerung
from opencivil.verbindungen.mittel.kopfbolzen import Betonzustand
from opencivil.verbindungen.mittel.schraube import Festigkeitsklasse, Scherfuge, Schraubengroesse
from opencivil.verbindungen.mittel.stabduebel import Bolzengroesse, Stabduebelgroesse
from opencivil.verbindungen.mittel.vollgewinde import Gewindegroesse
from opencivil.verbindungen.stuetzenknoten import Seite
from opencivil.web.anzeige import si, zahlformel, zeile


def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Eine Verbindung, die nicht rechnet: nur die Meldungen, warum."""
    return {"sichten": [], "koerper": [], "legende": [], "nicht_geprueft": [], "meldungen": meldungen,
            "aus_system": None, "vom_knoten": None}


def trotzdem(eintrag: VerbindungEintrag, form: Any = None) -> Dict[str, Any]:
    """Das Bild dessen, was schon gebaut ist, sonst aus den eingegebenen Zahlen -- keines, wo ein Profil nicht geht."""
    return {} if any(eintrag.regeln("")) else _bild(form or eintrag.form())


def _bild(form: Any) -> Dict[str, Any]:
    return {"sichten": [s.als_dict() for s in form.zeichnung()], "koerper": form.raumbild().als_liste(),
            "nicht_geprueft": list(form.nicht_geprueft())}


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was die Zeichnung einer Verbindung braucht."""
    teil = aufbau.bauteil(kennung)
    befund: Optional[Verbindungsbefund] = loesung.befunde.get(teil.objekt.rechnung.id)
    aus = {"aus_system": None, "vom_knoten": None, **_von_aussen(teil)}
    if befund is None:
        return {**leer([]), **trotzdem(teil.eintrag), **aus}
    return {**leer([]), **_bild(befund.form), "legende": _legende(teil.objekt, befund), **aus}


def _von_aussen(teil: Any) -> Dict[str, Any]:
    """
    Was die Kachel «Aus dem Balkensystem» oder «Aus dem Stahlknoten» zeigt -- leer ohne
    beides: zu welcher Wahl es gehört (nach einer anderen gilt es nicht mehr), die grauen
    Sätze, wie viele Kombinationen gerechnet sind, und die äussersten in kN und kNm.
    """
    von = teil.aus_system
    if von is None:
        return {}
    wahl = teil.eintrag.artteil.vom_knoten if von.quelle == "vom_knoten" else teil.eintrag.von_stabenden
    return {von.quelle: {"wahl": wahl.als_dict(), "hinweise": von.hinweise,
                         "anzahl": len(von.kraefte), "nimmt": list(von.nimmt),
                         "kraefte": [{"name": name, **{z: getattr(k, z) / 1e3 for z in ("V", "N", "M")}}
                                     for name, k in von.aeusserste()]}}


def _legende(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    """Was unter dem Bild steht, je Art -- ohne Rechnung nichts."""
    return _LEGENDEN[type(verbindung)](verbindung, befund) if befund.bereit else []


def _am_meisten(verbindung: Any, befund: Verbindungsbefund,
                wirkt: Callable[[Any], Schnittkraefte]) -> Optional[Dict[str, Any]]:
    """In welcher Kombination eine Schraube oder ein Stabdübel am meisten bekommt, und wie viel."""
    if not verbindung.kombinationen:
        return None
    bild = befund.bausteine.bild
    kraft, M, name = groesstes(((bild.groesste(s), s.M, k.name) for k in verbindung.kombinationen
                                for s in (wirkt(befund.wirkungen[k.kennung]),)),
                               lambda stelle: stelle[0].F)
    return {"name": name, "F": zahlformel("F_{Ed}", kraft.F, KN, 1),
            "M": zahlformel("M_{Ed}", abs(M), KNM, 2)}


def _an_schrauben(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    zeilen = [zeile(T("Der Hebelarm von der Naht zu den Schrauben ist {z}.",
                      z=zahlformel("z", si(befund.form.z * 1e3, MM), MM, 0)))]
    werte = _am_meisten(verbindung, befund, lambda w: w.schrauben[0])
    if werte:
        zeilen.append(zeile(T("Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den "
                              "Schrauben.", **werte)))
    return zeilen


def _an_der_platte(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    f = befund.form
    zeilen = [zeile(T("Die Platte ist {b} breit und kragt neben dem Steg {a} bis zu den Schrauben aus.",
                      b=zahlformel("b_p", si(f.b_p * 1e3, MM), MM, 0),
                      a=zahlformel("b_a", si(f.b_a * 1e3, MM), MM, 0)))]
    werte = _am_meisten(verbindung, befund, lambda w: w.schrauben[0])
    if werte:
        zeilen.append(zeile(T("Am meisten bekommt eine Schraube in «{name}»: {F}.", **werte)))
    return zeilen


def _an_winkeln(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    werte = _am_meisten(verbindung, befund, lambda w: w.schrauben[0])
    am_tragenden = _am_meisten(verbindung, befund, lambda w: w.schrauben[1])
    if not werte:
        return []
    return [zeile(T("Am Trägersteg bekommt eine Schraube am meisten in «{name}»: {F}, mit {M} in "
                    "allen zusammen.", **werte)),
            zeile(T("Am tragenden Bauteil bekommt eine am meisten in «{name}»: {F}, mit {M} in "
                    "den Schrauben eines Winkels.", **am_tragenden))]


def _am_knoten(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    zeilen = [zeile(T("Die strichpunktierte Linie ist die Systemlinie. An der hintersten Schraube "
                      "trägt das Knotenblech auf der Breite {b}.",
                      b=zahlformel("b_{eff}", si(befund.form.b_eff * 1e3, MM), MM, 0)))]
    werte = _am_meisten(verbindung, befund, lambda w: w.schrauben[0])
    if werte:
        zeilen.append(zeile(T("Am meisten bekommt eine Schraube in «{name}»: {F}, mit {M} in den "
                              "Schrauben.", **werte)))
    return zeilen


def _am_rohr(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    return [zeile(T("Die strichpunktierte Linie ist die Systemlinie. Am Anfang des Rohrs trägt das Knotenblech auf der "
                    "Breite {b}.", b=zahlformel("b_{eff}", si(befund.form.b_eff * 1e3, MM), MM, 0)))]


def _am_laschenstoss(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    k = groesstes(verbindung.kombinationen, lambda k: max(befund.wirkungen[k.kennung].zug,
                                                          befund.wirkungen[k.kennung].druck), default=None)
    if k is None:
        return []
    s = befund.wirkungen[k.kennung]
    return [zeile(T("Am meisten bekommen die Laschen an einem Flansch in «{name}»: {F}. Den Schrauben am Steg "
                    "bleiben {V} und {M}.", name=k.name, F=zahlformel("F_{Ed}", max(s.zug, s.druck), KN, 0),
                    V=zahlformel("V_{Ed}", abs(s.V), KN, 0), M=zahlformel("M_{Ed}", s.steg.M, KNM, 1)))]


def _am_stuetzenstoss(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    k = groesstes(verbindung.kombinationen, lambda k: befund.wirkungen[k.kennung].kontakt, default=None)
    if k is None or not befund.wirkungen[k.kennung].kontakt:
        return _am_laschenstoss(verbindung, befund)
    s = befund.wirkungen[k.kennung]
    return [zeile(T("In «{name}» gehen {N} durch die Fuge von Stück zu Stück. Die Laschen halten quer {V} und tragen "
                    "das Moment {M}.", name=k.name, N=zahlformel("N_{Ed}", -s.kontakt, KN, 0),
                    V=zahlformel("V_{Ed}", s.V, KN, 0), M=zahlformel("M_{Ed}", s.M, KNM, 1)))]


def _am_rahmen(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    k = groesstes(verbindung.kombinationen, lambda k: befund.wirkungen[k.kennung].H, default=None)
    if k is None:
        return []
    s = befund.wirkungen[k.kennung]
    return [zeile(T("Am meisten bekommt ein Flansch des Trägers in «{name}»: {H}. Im Schubfeld der Stütze "
                    "wirkt dann {V}.", name=k.name, H=zahlformel("H_{Ed}", s.H, KN, 0),
                    V=zahlformel("V_{Kn,Ed}", s.V_Kn, KN, 0)))]


def _am_holz(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    f = befund.form
    zeilen = [zeile(T("Der Hebelarm vom Gelenk zu den Stiften ist {z}.",
                      z=zahlformel("z", si(f.z * 1e3, MM), MM, f.z_stellen)))]
    werte = _am_meisten(verbindung, befund, lambda w: w.holz)
    if werte:
        zeilen.append(zeile(T("Am meisten bekommt ein Stift in «{name}»: {F}, mit {M} in allen "
                              "zusammen.", **werte)))
    return zeilen


def _an_naegeln(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    f = befund.form
    zeilen = [zeile(T("Der Hebelarm vom Gelenk zu den Nägeln ist {z}. Ein Nagel steckt {s} tief im "
                      "Holz.", z=zahlformel("z", si(f.z * 1e3, MM), MM, f.z_stellen),
                      s=zahlformel("s", si(f.eindringung * 1e3, MM), MM, 0)))]
    werte = _am_meisten(verbindung, befund, lambda w: w.holz)
    if werte:
        zeilen.append(zeile(T("Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit "
                              "{M} in allen zusammen.", **werte)))
    return zeilen


def _am_nagelstoss(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    f = befund.form
    zeilen = [zeile(T("Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu den "
                      "Nägeln ist {z}. Ein Nagel steckt {s} tief im Stab.",
                      z=zahlformel("z", si(f.z * 1e3, MM), MM, f.z_stellen),
                      s=zahlformel("s", si(f.eindringung * 1e3, MM), MM, 0)))]
    werte = _am_meisten(verbindung, befund, lambda w: w.holz)
    if werte:
        zeilen.append(zeile(T("Am meisten bekommen die zwei Nägel einer Stelle in «{name}»: {F}, mit "
                              "{M} in allen auf einer Seite.", **werte)))
    return zeilen


def _am_stoss(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    f = befund.form
    zeilen = [zeile(T("Gezeigt ist die rechte Hälfte des Stosses. Der Hebelarm von seiner Mitte zu "
                      "den Bolzen ist {z}.", z=zahlformel("z", si(f.z * 1e3, MM), MM, f.z_stellen)))]
    werte = _am_meisten(verbindung, befund, lambda w: w.holz)
    if werte:
        zeilen.append(zeile(T("Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen auf "
                              "einer Seite.", **werte)))
    return zeilen


def _am_kreuz(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    werte = _am_meisten(verbindung, befund, lambda w: w.holz)
    if not werte:
        return []
    return [zeile(T("Am meisten bekommt ein Bolzen in «{name}»: {F}, mit {M} in allen zusammen.",
                    **werte))]


def _in_der_fuge(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    flaeche = befund.bausteine.flaechen[0]
    return [zeile(T("Hervorgehoben ist die Fläche, die drückt: {b} breit und {l} lang.",
                    b=zahlformel("b_K", si(flaeche.b * 1e3, MM), MM, 0),
                    l=zahlformel("l_K", si(flaeche.l * 1e3, MM), MM, 0)))]


def _am_versatz(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    v = befund.bausteine
    return [zeile(T("Hervorgehoben ist die Stirn, die drückt. Das Vorholz schert auf {a} ab.",
                    a=zahlformel("a", si(v.a * 1e3, MM), MM, 0)))]


def _an_schraegen_schrauben(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    k = groesstes(verbindung.kombinationen, lambda k: max(befund.wirkungen[k.kennung].zug,
                                                          befund.wirkungen[k.kennung].druck), default=None)
    if k is None:
        return []
    s = befund.wirkungen[k.kennung]
    zug, druck = zahlformel("F_{ax,t,Ed}", s.zug, KN, 2), zahlformel("F_{ax,c,Ed}", s.druck, KN, 2)
    return [zeile(T("Am meisten bekommen die Schrauben in «{name}»: {zug} Zug und {druck} Druck je Schraube.",
                    name=k.name, zug=zug, druck=druck) if s.druck and s.zug else
                  T("Am meisten bekommen die Schrauben in «{name}»: {zug} Zug je Schraube.", name=k.name,
                    zug=zug) if s.zug else
                  T("Am meisten bekommen die Schrauben in «{name}»: {druck} Druck je Schraube.", name=k.name,
                    druck=druck))]


def _am_formteil(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    return [zeile(T("Das Blechteil ist nur angedeutet: wie dick es ist und wo genau seine Nägel sitzen, steht "
                    "im Datenblatt."))]


def _am_fuss(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    fuss = befund.bausteine
    c = zahlformel("c", si(befund.form.c * 1e3, MM), MM, 0)
    return [zeile(T("Hervorgehoben ist die Fläche, die drückt: neben Flansch und Steg reicht sie "
                    "höchstens {c} weit.", c=c)),
            zeile(T("In der Mitte belastet trägt sie {N}.",
                    N=zahlformel("N_{Rd}", fuss.aufstand.A * fuss.f, KN, 0)))]


def _an_den_ankern(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    fuss = befund.bausteine
    zeilen = [zeile(T("Hervorgehoben sind die Streifen, die unter den Flanschen drücken: jeder trägt {C}.",
                      C=zahlformel("C_{Rd}", fuss.C_Rd, KN, 0)))]
    k = groesstes(verbindung.kombinationen, lambda k: befund.wirkungen[k.kennung].T, default=None)
    if k is not None and befund.wirkungen[k.kennung].T > 0.0:
        T_Ed = befund.wirkungen[k.kennung].T
        zeilen.append(zeile(T("Am meisten Zug bekommen die Anker in «{name}»: {T_Ed} auf einer Seite, "
                              "{F} je Anker.", name=k.name, T_Ed=zahlformel("T_{Ed}", T_Ed, KN, 0),
                              F=zahlformel("F_{t,Ed}", T_Ed / fuss.anker.n, KN, 0))))
    return zeilen


def _unter_dem_traeger(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    a = befund.bausteine
    return [zeile(T("Hervorgehoben ist die Fläche, die drückt: sie trägt {N}. Der Steg darüber leitet {F} ein.",
                    N=zahlformel("R_{P,Rd}", a.l_eff * a.b_eff * a.f, KN, 0),
                    F=zahlformel("F_{Rd}", min(a.F_w, a.druck.F), KN, 0)))]


def _unter_der_holzstuetze(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    fuss = befund.bausteine
    zeilen = [zeile(T("Hervorgehoben ist die Fläche, die drückt: neben der Stütze reicht sie höchstens {c} "
                      "weit. Sie trägt {N}.", c=zahlformel("c", si(befund.form.c * 1e3, MM), MM, 0),
                      N=zahlformel("R_{B,d}", fuss.f_B * fuss.A_B, KN, 0)))]
    if fuss.halt is Halt.PRODUKT:
        zeilen.append(zeile(T("Der Stützenschuh ist nicht gezeichnet: seine Form steht im Datenblatt.")))
    return zeilen


def _unter_der_schwelle(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    fuss = befund.bausteine
    zeilen = [zeile(T("Unter der Schwelle tragen Mörtel und Beton {N} im Streifen.",
                      N=zahlformel("R_{B,d}", fuss.f_B * fuss.A_B, KN, 0)))]
    if fuss.halt is Halt.PRODUKT:
        zeilen.append(zeile(T("Die Anker sind nur angedeutet: ihre Form steht im Datenblatt.")))
    return zeilen


def _an_der_betonfuge(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    fuge = befund.bausteine
    if fuge.staebe is None:
        return [zeile(T("Durch die Fuge gehen keine Stäbe."))]
    return [zeile(T("Durch die Fuge gehen im Streifen {A}, auf alle Lagen zusammen.",
                    A=zahlformel("A_s", fuge.A_s, MM2, 0)))]


def _an_der_ankerplatte(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    b = befund.bausteine
    return [zeile(T("Im Schnitt zeigt die Linie, wo die Querkraft angreift. Die Bolzen halten {h} tief, und der "
                    "Beton bricht mit ihnen bis {c} daneben aus.",
                    h=zahlformel("h_{ef}", si(b.bolzen.bolzen.h_ef * 1e3, MM), MM, 0),
                    c=zahlformel(r"1.5 \cdot h_{ef}", si(b.bolzen.bolzen.h_ef * 1.5e3, MM), MM, 0)))]


def _am_koecher(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    k = befund.bausteine
    masse = dict(h=zahlformel("t/3", si(k.h_o * 1e3, MM), MM, 0), z=zahlformel("z", si(k.z * 1e3, MM), MM, 0))
    return [zeile(T("Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten ebenso auf der anderen Seite: "
                    "die zwei Kräfte liegen {z} auseinander.", **masse) if k.glatt else
                  T("Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten geht die Kraft am Fuss in die "
                    "Platte: die zwei liegen {z} auseinander.", **masse))]


def _an_der_stuetze(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    wirkungen = [befund.wirkungen[k.kennung] for k in verbindung.kombinationen]
    if not wirkungen:
        return []
    N, V = min(w.unten.N for w in wirkungen), max(abs(w.V) for w in wirkungen)
    return [zeile(T("Unter dem Knoten wirkt in der Stütze {N}, zwischen den Anschlüssen höchstens {V}.",
                    N=zahlformel("N", N, KN, 0), V=zahlformel("V", V, KN, 0)))]


def _an_der_konsole(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    s = befund.bausteine
    return [zeile(T("In der Ansicht zeigt die Linie, wie die Last in die Stütze geht; oben hält sie das Zugband mit "
                    "{A}. Die Bügel sind nicht gezeichnet.", A=zahlformel("A_s", s.zugband.A_s, MM2, 0)))]


def _am_ausgeklinkten_ende(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    s = befund.bausteine
    return [zeile(T("In der Ansicht zeigt die Linie, wie die Auflagerkraft nach oben zu den Bügeln geht. Diese haben "
                    "zusammen {A}, das Zugband der Nase {B}. Die übrigen Bügel sind nicht gezeichnet.",
                    A=zahlformel("A_{s,h}", s.aufhaengung.A_s, MM2, 0), B=zahlformel("A_s", s.zugband.A_s, MM2, 0)))]


def _am_freien_knoten(verbindung: Any, befund: Verbindungsbefund) -> List[list]:
    k = groesstes(verbindung.kombinationen, lambda k: befund.wirkungen[k.kennung].groesste,
                  default=None) if befund.wirkungen else None
    if k is None or not befund.wirkungen[k.kennung].groesste:
        return []
    return [zeile(T("Am meisten geht in «{name}» durch eine Fuge: {F}.", name=k.name,
                    F=zahlformel("F_{Ed}", befund.wirkungen[k.kennung].groesste, KN, 0)))]


#: Je Art, was unter ihrem Bild steht.
_LEGENDEN: Dict[type, Callable[[Any, Verbindungsbefund], List[list]]] = {
    Fahnenblech: _an_schrauben, Stirnplatte: _an_der_platte,
    Winkelanschluss: _an_winkeln, Knotenblech: _am_knoten, Rohranschluss: _am_rohr, Rahmenknoten: _am_rahmen,
    Stahlknoten: _an_der_stuetze, FreierKnoten: _am_freien_knoten,
    Traegerstoss: _am_laschenstoss,
    Stuetzenstoss: _am_stuetzenstoss,
    Schlitzblech: _am_holz, Aussenbleche: _am_holz, Genagelt: _an_naegeln, Laschenstoss: _am_stoss, Nagelstoss: _am_nagelstoss,
    Gekreuzt: _am_kreuz,
    Schwelle: _in_der_fuge, Holzauflager: _in_der_fuge,
    Strebenversatz: _am_versatz,
    Vollgewindeanschluss: _an_schraegen_schrauben, Balkenschuh: _am_formteil,
    Winkelverbinder: _am_formteil,
    Stuetzenfuss: _am_fuss, Eingespannt: _an_den_ankern,
    Stahlauflager: _unter_dem_traeger, Ankerplatte: _an_der_ankerplatte,
    Holzstuetze: _unter_der_holzstuetze, SchwelleAufBeton: _unter_der_schwelle,
    Betonierfuge: _an_der_betonfuge, Bewehrungsanschluss: _an_der_betonfuge, Konsole: _an_der_konsole,
    Koecherfuss: _am_koecher,
    Betonauflager: _am_ausgeklinkten_ende}


def katalog() -> Dict[str, Any]:
    """
    Die Wahlen einer Verbindung -- je ein Schalter --, zuerst ihre Paarungen,
    je mit ihren Arten, dann je Art die eigenen; die Reihen mit I-Profilen und
    die Hilfe.
    """
    return {
        "paarungen": stellungen(Paarung, bild="vb-paarung",
                                arten=lambda p: stellungen(p.arten, bild="vb-art")),
        "anschluesse": stellungen(Anschluss, bild="vb-anschluss"),
        "auflagen": stellungen(Auflage, bild="vb-anschluss"),
        "ausklinkungen": stellungen(Ausklinkung, bild="vb-ende"),
        "gelenke": stellungen(Gelenk),
        "lagen": stellungen(Blechlage),
        "groessen": stellungen(Schraubengroesse),
        "klassen": stellungen(Festigkeitsklasse),
        "fugen": stellungen(Scherfuge),
        "spalten": stellungen(Spalten),
        "abstaende": stellungen(Abstandswahl),
        "reihen": [r.kurz for r in PROFILREIHEN if r.form is I_PROFIL],
        "stabformen": stellungen(knotenblech.Stabform),
        "stabzahlen": stellungen(knotenblech.Stabzahl),
        "schenkel": stellungen(knotenblech.Schenkelwahl),
        "systemlinien": stellungen(knotenblech.Systemlinie),
        "rohrreihen": [r.kurz for r in PROFILREIHEN if r.form.bauart in ROHRE],
        "rohrseiten": stellungen(rohr.Rohrseite),
        "flanschlaschen": stellungen(profilstoss.Flanschlaschen, bild="vb-flanschlaschen"),
        "momentwege": stellungen(profilstoss.Momentweg),
        "stossdruckwege": stellungen(stuetzenstoss.Druckweg, bild="vb-stossdruck"),
        "stuetzenenden": stellungen(rahmenknoten.Stuetzenende, bild="vb-stuetzenende"),
        "nahtarten": stellungen(rahmenknoten.Nahtart),
        "rippen": stellungen(rahmenknoten.Rippenwahl, bild="vb-rippen"),
        "schubfelder": stellungen(rahmenknoten.Verstaerkung, bild="vb-schubfeld"),
        "winkelzahlen": stellungen(winkelanschluss.Winkelzahl, bild="vb-winkelzahl"),
        "stegschenkel": stellungen(winkelanschluss.Stegschenkel),
        "winkel": [{"name": w.name, "ungleich": not w.gleichschenklig} for w in WINKEL.values()],
        "stabduebel": stellungen(Stabduebelgroesse),
        "bolzen": stellungen(Bolzengroesse),
        "holzabstaende": stellungen(holzende.Abstandswahl),
        "naegel": stellungen(Nagelgroesse),
        "bohrungen": stellungen(Bohrung),
        "nagelabstaende": stellungen(lochblech.Nagelabstand),
        "stossnaegel": stellungen(Drahtgroesse),
        "nagelarten": stellungen(Nagelart),
        "stossnagelabstaende": stellungen(nagelstoss.Nagelabstand),
        "kreuzabstaende": stellungen(gekreuzt.Kreuzabstand),
        "anordnungen": stellungen(gekreuzt.Anordnung, bild="vb-kreuz"),
        "blechzahlen": stellungen(schlitzblech.Blechzahl),
        "teilungen": stellungen(schlitzblech.Teilung),
        "stiftlagen": stellungen(holzende.Stiftlage),
        "verstaerkungen": stellungen(holzende.Verstaerkung),
        "querdruckverfahren": stellungen(Verfahren),
        "eindrueckungen": stellungen(Eindrueckung),
        "unterlagen": stellungen(Unterlage, bild="vb-unterlage"),
        "kerblagen": stellungen(Kerblage, bild="vb-kerbe"),
        "versatzformen": stellungen(Versatzform, bild="vb-versatz"),
        "gewindegroessen": stellungen(Gewindegroesse),
        "schraubenstellungen": stellungen(vollgewinde.Schraubenstellung, bild="vb-schraeg"),
        "schraubenprodukte": stellungen(vollgewinde.Schraubenprodukt),
        "datenblattwerte": stellungen(Datenblattwert),
        "verbinderzahlen": stellungen(Winkelzahl),
        "druckwege": stellungen(stuetzenfuss.Druckweg),
        "querrichtungen": stellungen(stuetzenfuss.Querrichtung, bild="vb-richtung"),
        "schubwege": stellungen(stuetzenfuss.Schubweg, bild="vb-schub"),
        "verankerungen": stellungen(Verankerung, bild="vb-anker"),
        "betonzustaende": stellungen(Betonzustand, bild="vb-zustand"),
        "schalungen": stellungen(Schalung, bild="vb-schalung"),
        "halte": stellungen(Halt, bild="vb-halt"),
        "fugenflaechen": stellungen(Fugenflaeche),
        "stablagen": stellungen(Stablage, bild="vb-lage"),
        "stabenden": stellungen(Stabende, bild="vb-stabende"),
        "seiten": stellungen(Seite, bild="vb-seite"),
        "teilarten": stellungen(Teilart),
        "teilenden": stellungen(Teilende),
        "teilkanten": stellungen(Kante),
        "fugenarten": stellungen(freie_fugen.Fugenart),
        "freie_bohrungen": stellungen(freie_fugen.Bohrung),
        "freie_reihen": [r.kurz for r in PROFILREIHEN if r.form is I_PROFIL or r.form.bauart is Bauart.KASTEN],
        "freier_anfang": startknoten().als_dict(),
        "am_knoten": [a.value for a, klasse in ARTEN.items() if klasse.AM_KNOTEN],
        "nimmt": {a.value: list(klasse.NIMMT) for a, klasse in ARTEN.items()},
        "stossartig": [a.value for a, klasse in ARTEN.items() if klasse.STOSSARTIG],
        "hilfe": HILFE,
    }
