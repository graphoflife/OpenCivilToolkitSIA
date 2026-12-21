"""
opencivil/web/erddruckdaten.py -- was die Oberflaeche von einem Erddruck zeichnet.

VERANTWORTUNG:
Je Wand die Zahlen ihres Bilds, wie der Kern sie gerechnet hat
(:class:`~opencivil.erddruck.wand.Befund`), in kN, m und Grad: je Strecke
der Erddruck waagrecht aus Boden und ständiger Auflast, was die
veränderliche Auflast dazugibt, und der Wasserdruck, je an ihrer Ober- und
Unterkante; die Resultierenden, charakteristisch, mit der Tiefe ihres
Angriffspunkts und ihrem Zeichen; der Gleitkeil aus seinen Ecken -- oder,
wo es keinen gibt, der Satz, der das am Ort sagt. Dazu die Legende unter
dem Bild (:mod:`opencivil.web.anzeige`) und die Hinweise des Kerns. Höhe,
Neigungen, Auflast, Schichten und Wasserspiegel liest die Oberfläche aus
dem Eintrag: so steht die Wand auch da, solange sie nicht rechnet.

Gerechnet wird hier nichts: alles steht im Befund. Die Sätze der Legende
sind, wo es sie dort schon gibt, die der Herleitung.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from opencivil.core.einheiten import KN_PRO_M, M
from opencivil.core.latex import Mathe
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import stellungen
from opencivil.erddruck.hilfe import HILFE
from opencivil.erddruck.wand import (
    Befund, Erddruckart, Kraefte, Resultierende, Wandreibung, Zugzone,
)
from opencivil.erddruck.werk import Grundwasser, befund_von
from opencivil.projekt import Aufbau
from opencivil.web.anzeige import masszahl, si, zahlformel, zeile

#: Was die Zeichnung sagt, wo beim Ruhedruck der Keil stünde.
OHNE_KEIL_IN_RUHE = T("Beim Ruhedruck gleitet der Boden nicht – es gibt keinen Gleitkeil.")

#: Was sie sagt, wo die Gleitfläche das Gelände nie erreicht -- wie die Herleitung.
OHNE_KEIL_PARALLEL = T("Die Gleitfläche liefe parallel zum Gelände – der Keil endet nicht und "
                       "wird nicht gezeichnet.")


def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Was die Zeichnung einer Wand bekommt, die nicht rechnet: nichts vom
    Kern, nur die Meldungen, warum -- die Wand selbst zeichnet sie aus dem
    Eintrag.
    """
    return {"gerechnet": False, "strecken": [], "kraefte": [], "keil": None, "ohne_keil": "",
            "legende": [], "meldungen": meldungen}


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was die Zeichnung einer Wand braucht -- leer, solange der Lauf sie nicht gerechnet hat."""
    befund: Optional[Befund] = befund_von(loesung, aufbau.bauteil(kennung).objekt)
    if befund is None or not befund.gerechnet:
        return leer([m.als_dict() for m in befund.meldungen] if befund is not None else [])
    k = befund.charakteristisch
    passiv = befund.wand.art is Erddruckart.PASSIV
    keil = befund.gleitkeil
    return {
        "gerechnet": True,
        "strecken": [{"oben": s.oben, "unten": s.unten, "e": list(s.e_h), "e_q": list(s.e_h_q),
                      "w": list(s.w)} for s in befund.strecken],
        "kraefte": [*_kraft("erddruck", "E_ph,k" if passiv else "E_h,k",
                            "E_pv,k" if passiv else "E_v,k", k.erddruck),
                    *_kraft("wasser", "W_h,k", "", k.wasser)],
        "keil": None if keil is None else {"ecken": [list(p) for p in keil.ecken],
                                           "gestrichelt": keil.gestrichelt},
        "ohne_keil": "" if keil is not None else (
            OHNE_KEIL_IN_RUHE if befund.wand.art is Erddruckart.RUHE else OHNE_KEIL_PARALLEL),
        "legende": _legende(befund),
        "meldungen": [m.als_dict() for m in befund.meldungen],
    }


def _kraft(art: str, zeichen_h: str, zeichen_v: str, r: Resultierende) -> List[Dict[str, Any]]:
    """
    Eine Resultierende fürs Bild: waagrecht und lotrecht in kN/m, die Tiefe
    ihres Angriffspunkts ab dem Kopf der Wand in m -- keine, wo nichts drückt.
    """
    if r.z_h is None:
        return []
    return [{"art": art, "h": r.h, "v": r.v, "z": r.z_h, "zeichen_h": zeichen_h,
             "zeichen_v": zeichen_v}]


def _legende(befund: Befund) -> List[Any]:
    """
    Unter dem Bild: was die Art heisst, was die Figur zeigt, die
    Resultierenden und die Bemessungswerte je Meter -- wie die Kennzahlen --
    und was der Keil zeigt.
    """
    wand, k, d = befund.wand, befund.charakteristisch, befund.bemessung
    passiv = wand.art is Erddruckart.PASSIV
    zeilen: List[Any] = [zeile(T("{satz}.", satz=wand.art.erklaerung))]
    figur = [T("Links der Erdwiderstand waagrecht, charakteristisch, in kN/m².") if passiv else
             T("Links der Erddruck waagrecht, charakteristisch, in kN/m².")]
    if any(abs(e) > 1e-9 for s in befund.strecken for e in s.e_h_q):
        figur.append(T("Heller der Teil aus der veränderlichen Auflast."))
    if k.wasser.h > 0.0:
        figur.append(T("Aussen daran der Wasserdruck."))
    zeilen.append(zeile(verbunden(figur, " ")))
    zeilen += _resultierende(k, passiv)
    zeilen.append(_bemessung(d, passiv))
    keil = befund.gleitkeil
    if keil is not None:
        zeilen.append(zeile(
            T("Beim erhöhten aktiven Erddruck gleitet der Boden nicht: der Keil zeigt nur, wo der "
              "aktive Erddruck ihn gleiten liesse.") if keil.gestrichelt else
            T("Vom Fuss der Wand an läuft die Gleitfläche in jeder Schicht unter deren ϑ bis zur "
              "nächsten Grenze, in der obersten bis zum Gelände.")))
    return zeilen


def _resultierende(k: Kraefte, passiv: bool) -> List[Any]:
    """
    Die Resultierende des Erddrucks, charakteristisch, und die des Wassers,
    je mit ihrer Tiefe -- je eine Zeile.
    """
    erddruck = k.erddruck
    zeilen: List[Any] = []
    if erddruck.z_h is not None:
        zeilen.append(zeile(T("Charakteristisch {E_h} und {E_v}, in der Tiefe {z}.",
                              E_h=zahlformel(r"E_{ph,k}" if passiv else r"E_{h,k}",
                                             si(erddruck.h, KN_PRO_M), KN_PRO_M, 1),
                              E_v=zahlformel(r"E_{pv,k}" if passiv else r"E_{v,k}",
                                             si(erddruck.v, KN_PRO_M), KN_PRO_M, 1),
                              z=zahlformel("z", erddruck.z_h, M, 2))))
    if k.wasser.z_h is not None:
        zeilen.append(zeile(T("Das Wasser {W}, in der Tiefe {z}.",
                              W=zahlformel(r"W_{h,k}", si(k.wasser.h, KN_PRO_M), KN_PRO_M, 1),
                              z=zahlformel("z", k.wasser.z_h, M, 2))))
    return zeilen


def _bemessung(d: Kraefte, passiv: bool) -> List[Any]:
    """Die Bemessungswerte je Meter Wand, wie die Kennzahlen."""
    werte = ([(r"R_{h,d}", d.boden.h), (r"R_{v,d}", d.boden.v)] if passiv
             else [(r"E_{h,d}", d.erddruck.h), (r"E_{v,d}", d.erddruck.v)])
    if d.wasser.h > 0.0:
        werte.append((r"W_{h,d}", d.wasser.h))
    formel = Mathe(r",\quad ".join(f"{zeichen} = {masszahl(si(wert, KN_PRO_M), KN_PRO_M, 1)}"
                                   for zeichen, wert in werte))
    return zeile(T("Bemessungswerte je Meter Wand: {werte}.", werte=formel))


def katalog() -> Dict[str, Any]:
    """
    Die Wahlen einer Wand im Erddruck -- je ein Schalter, das Wort auf dem
    Knopf, darüber, was es heisst --, die Art mit ihrem Bild: wie weit die
    Wand nachgibt, und ob mit ihr eine Zugzone zählt, nur mit dem aktiven
    Erddruck.
    """
    return {
        "arten": stellungen(Erddruckart, bild="erddruckart", zugzone=lambda a: a.mit_aktivem),
        "wandreibungen": stellungen(Wandreibung),
        "zugzonen": stellungen(Zugzone),
        "grundwasser": stellungen(Grundwasser),
        # Die Hilfe je Kapitel, mit den Zahlen, mit denen der Kern rechnet.
        "hilfe": HILFE,
    }
