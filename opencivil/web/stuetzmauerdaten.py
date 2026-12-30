"""
opencivil/web/stuetzmauerdaten.py -- was die Oberfläche von einer Stützmauer zeichnet.

VERANTWORTUNG:
Je Mauer die Zahlen ihres Schnitts, wie der Kern sie gerechnet hat
(:class:`~opencivil.stuetzmauer.kraefte.Befund`), in kN und m, je Meter: je
Körper sein Gewicht und wo es angreift, und je Sohlfall die Pressung unter
der Sohle -- x ab der Vorderkante nach hinten --, die Resultierende und der
Erddruck, der dort gilt: je Strecke der Druck aus Boden, veränderlicher
Auflast und Wasser an der gedachten Ebene oder an der Rückseite, die Tiefe
ab der Oberkante der Mauer --, dazu die Bewehrung als Linien und Punkte,
keine in einer Schwergewichtsmauer. Dazu die Legende unter dem Bild
(:mod:`opencivil.web.anzeige`) und die Hinweise des Kerns. Mauer, Gelände, Schichten und Wasserspiegel liest
die Oberfläche aus dem Eintrag: so steht die Mauer auch da, solange sie
nicht rechnet.

Gerechnet wird hier nichts, was nicht der Kern schon weiss.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from opencivil.core.einheiten import KN_PRO_M, KN_PRO_M2, KNM_PRO_M, M
from opencivil.core.latex import zahlformel
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T
from opencivil.core.wahl import stellungen
from opencivil.erddruck import wand as erddruck
from opencivil.erddruck.werk import Grundwasser
from opencivil.projekt import Aufbau
from opencivil.stuetzmauer.fugen import Fugenflaeche
from opencivil.stuetzmauer.geometrie import Bauart
from opencivil.stuetzmauer.hilfe import HILFE
from opencivil.stuetzmauer.kraefte import Befund, Mauerdruck, Sohle, Sohlfall
from opencivil.stuetzmauer.schnitte import Betonbefund, Laengslage, Lage
from opencivil.web.anzeige import si, zeile


#: So viele Längseisen zeichnet eine Lage höchstens.
HOECHSTENS_GEZEICHNET = 400

#: Der Sohlfall auf dem Schalter über dem Bild; was er heisst, steht darüber.
KNOPF = {Sohlfall.SUP: T("Gewicht ungünstig"), Sohlfall.INF: T("Gewicht günstig"),
         Sohlfall.KIPPEN: T("Kippen", zusammenhang="fundament"),
         Sohlfall.KERN: T("Kern", zusammenhang="sohle"), Sohlfall.SETZUNG: T("Setzung")}


def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Eine Mauer, die nicht rechnet: nichts vom Kern, nur die Meldungen, warum."""
    return {"gerechnet": False, "koerper": [], "bewehrung": [], "faelle": [], "legende": [],
            "meldungen": meldungen}


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was die Zeichnung einer Mauer braucht -- leer, solange der Lauf sie nicht gerechnet hat."""
    befund: Optional[Befund] = loesung.befunde.get(aufbau.bauteil(kennung).objekt.rechnung.id)
    if befund is None or not befund.bereit:
        return leer([m.als_dict() for m in befund.meldungen] if befund is not None else [])
    return {
        "gerechnet": True,
        "koerper": [{"zeichen": k.zeichen, "G": k.G, "x": k.x} for k in befund.koerper],
        "bewehrung": [] if befund.beton is None else _bewehrung(befund.beton),
        "faelle": [_fall(befund, s) for s in befund.sohlen.values()],
        "legende": _legende(befund, aufbau.bauteil(kennung).eintrag.fuge),
        "meldungen": [m.als_dict() for m in befund.meldungen],
    }


def _bewehrung(b: Betonbefund) -> List[Dict[str, Any]]:
    """
    Die Stäbe im Schnitt, in m wie die Mauer, je mit ihrem Durchmesser: je
    Lage eine Linie, die der Wand gerade in die Fussplatte hinein, und die
    Längseisen daran als Punkte im Abstand s_l. Wie die Stäbe enden und um
    die Ecke gehen, rechnet der Kern nicht -- darum zeichnet sie das Bild
    gerade.
    """
    bew, form = b.bewehrung, b.mauer.form
    aussen = bew.laengs is Laengslage.AUSSEN
    tief = form.H - bew.c[Lage.PLATTE_UNTEN]
    heraus: List[Dict[str, Any]] = []
    for lage in Lage:
        phi, c = bew.phi[lage], bew.c[lage]

        def stelle(anteil: float, achse: float) -> List[float]:
            """Ein Punkt der Lage: wie weit auf ihr, und seine Achse unter der Oberfläche des Betons."""
            if lage.wand:
                z = c + anteil * (tief - c)
                return ([form.x_R - achse, z] if lage is Lage.WAND_HINTEN
                        else [form.vorderseite(min(z, form.h_W)) + achse, z])
            oben = lage is Lage.PLATTE_OBEN
            return [c + anteil * (form.B - 2.0 * c), form.h_W + achse if oben else form.H - achse]

        laenge = tief - c if lage.wand else form.B - 2.0 * c
        if laenge <= 0.0:
            continue
        achse = c + phi / 2.0 + (bew.phi_l if aussen else 0.0)
        laengs = achse + (phi + bew.phi_l) / (-2.0 if aussen else 2.0)
        knick = [form.h_W] if lage is Lage.WAND_VORN else []
        anteile = [0.0, *((z - c) / laenge for z in knick), 1.0]
        n = min(int(laenge / bew.s_l) + 1, HOECHSTENS_GEZEICHNET)
        heraus += [{"linie": [stelle(a, achse) for a in anteile], "phi": phi},
                   {"punkte": [stelle(i * bew.s_l / laenge, laengs) for i in range(n)],
                    "phi": bew.phi_l}]
    return heraus


def _fall(befund: Befund, s: Sohle) -> Dict[str, Any]:
    """
    Ein Sohlfall: sein Name, die Pressung längs x mit ihrem grössten Wert
    -- keine, wo die Resultierende die Sohle verlässt --, wo die
    Resultierende steht, der Erddruck, der in ihm gilt, und seine Zeile der
    Legende.
    """
    druck = befund.erddruck_gebrauch if s.fall.gebrauch else befund.erddruck
    p, B = s.pressung, befund.mauer.form.B
    return {
        "fall": s.fall.value,
        "name": s.fall.beschriftung,
        "knopf": KNOPF[s.fall],
        # Der Kern zählt x in der Pressung ab der Mitte nach vorn.
        "verlauf": [] if p is None else sorted([B / 2.0 - x, sigma / 1e3] for x, sigma in p.laengs_x()),
        "groesste": None if p is None else p.maximum / 1e3,
        "resultierende": None if s.e is None else {"N": s.N, "x": B / 2.0 - s.e},
        "art": druck.wand.art.beschriftung,
        "strecken": _strecken(druck, befund.mauer.ueber_kopf),
        "legende": _fallzeile(s),
    }


def _strecken(druck: erddruck.Befund, ueber_kopf: float) -> List[Dict[str, Any]]:
    """Der Druck je Strecke, charakteristisch, die Tiefe ab der Oberkante der Mauer."""
    return [{"oben": s.oben - ueber_kopf, "unten": s.unten - ueber_kopf, "e": list(s.e_h),
             "e_q": list(s.e_h_q), "w": list(s.w)} for s in druck.strecken]


def _fallzeile(s: Sohle) -> List[dict]:
    """Die Zeile des gezeigten Sohlfalls: N, T und M an der Sohle, Ausmitte und grösste Pressung."""
    werte = dict(fall=s.fall.beschriftung, N=zahlformel("N", si(s.N, KN_PRO_M), KN_PRO_M, 0),
                 T=zahlformel("T", si(s.H, KN_PRO_M), KN_PRO_M, 0),
                 M=zahlformel("M", si(s.M, KNM_PRO_M), KNM_PRO_M, 0))
    if s.pressung is None:
        return zeile(T("{fall}: {N}, {T}, {M} – die Resultierende liegt nicht innerhalb der "
                       "Sohle, keine Pressung.", **werte))
    return zeile(T("{fall}: {N}, {T}, {M}, {e}, {sigma}", **werte, e=zahlformel("e", s.e, M, 2),
                   sigma=zahlformel(r"\sigma_{max}", s.pressung.maximum, KN_PRO_M2, 0)))


def _legende(befund: Befund, fuge: Fugenflaeche) -> List[list]:
    """Die Zeilen, die für jeden Sohlfall gelten."""
    if befund.beton is not None:
        zeilen = [zeile(T("Gestrichelt die gedachte Ebene am Ende der Fussplatte, rechts daran "
                          "der Erddruck waagrecht, charakteristisch, in kN/m²; heller der Teil "
                          "aus der veränderlichen Auflast."))]
    else:
        zeilen = [zeile(T("An der Rückseite der Erddruck waagrecht, charakteristisch, in kN/m²; "
                          "heller der Teil aus der veränderlichen Auflast."))]
    if befund.mauer.wasser is not None:
        zeilen.append(zeile(T("Aussen daran der Wasserdruck.")))
    zeilen.append(zeile(T("Die Pfeile sind die Gewichte, charakteristisch; unter der Sohle die "
                          "Pressung mit den Beiwerten des gewählten Falls und wo ihre "
                          "Resultierende steht. Alles je Meter Mauer.")))
    if befund.beton is None:
        zeilen.append(zeile(T("Unbewehrter Beton, die Betonierfugen: {flaeche}.",
                              flaeche=fuge.beschriftung)))
        return zeilen
    bew = befund.beton.bewehrung
    stab = {lage: f"⌀{bew.phi[lage] * 1e3:g}@{bew.s[lage] * 1e3:g}" for lage in Lage}
    zeilen.append(zeile(T("Bewehrung: Wand hinten {wh}, vorn {wv}; Fussplatte oben {po}, unten "
                          "{pu}; längs {l} auf jeder Seite.", wh=stab[Lage.WAND_HINTEN],
                          wv=stab[Lage.WAND_VORN], po=stab[Lage.PLATTE_OBEN],
                          pu=stab[Lage.PLATTE_UNTEN],
                          l=f"⌀{bew.phi_l * 1e3:g}@{bew.s_l * 1e3:g}")))
    return zeilen


def katalog() -> Dict[str, Any]:
    """Die Wahlen einer Stützmauer -- je ein Schalter -- und die Hilfe je Kapitel."""
    return {
        "bauarten": stellungen(Bauart, bild="mauerart"),
        "fugen": stellungen(Fugenflaeche),
        "druecke": stellungen(Mauerdruck, bild="erddruckart"),
        "grundwasser": stellungen(Grundwasser),
        "laengs": stellungen(Laengslage),
        "hilfe": HILFE,
    }
