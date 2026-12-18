"""
opencivil/web/fundamentdaten.py -- was die Oberflaeche von einem Einzel- oder Streifenfundament zeichnet.

VERANTWORTUNG:
Je Fundament die Zahlen von Schnitt und Grundriss, in m und kN: der Umriss
des Betons im Schnitt durch die Achse in x -- mit der Bodenplatte daneben
--, die Stuetze oder Wand, der Grundriss, der Baugrund mit Terrain,
Grundwasser und Schichten, die Schnitte der Nachweise und je Kombination
und Gewicht die Pressung unter der Sohle (``faelle``). Dazu die Legende
unter dem Bild (:mod:`opencivil.web.anzeige`).

Gerechnet wird hier nichts, was nicht der Kern schon weiss: die Schnitte
legen dieselben Funktionen wie die Nachweise
(:func:`~opencivil.fundament.schnitte.biegestellen`,
:func:`~opencivil.fundament.schnitte.querkraftstellen`,
:func:`~opencivil.fundament.schnitte.rundschnitte`), die Pressung ist die
des Befunds, und ihr Verlauf laengs x steht an den Raendern der Sohle und
dort, wo die Fuge zu klaffen beginnt -- dazwischen ist er gerade.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from opencivil.core.einheiten import KN, KN_PRO_M, KN_PRO_M2
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T, verbunden
from opencivil.fundament import schnitte
from opencivil.fundament.bauteil import Betonfundament, Fundamentbefund
from opencivil.fundament.gemeinsam import d_der_platte
from opencivil.fundament.geometrie import Form, Geometrie
from opencivil.fundament.pressung import Pressung
from opencivil.projekt import Aufbau
from opencivil.projekt.aufbau.fundament import baugrund_lesen
from opencivil.projekt.meldung import ort_von
from opencivil.querschnitt.platte import Richtung
from opencivil.web.anzeige import zahlformel, zeile


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """Was Schnitt und Grundriss eines Fundaments brauchen -- ohne Befund nur die Legende."""
    teil = aufbau.teile[kennung]
    fundament: Betonfundament = teil.objekt
    befund: Optional[Fundamentbefund] = loesung.befunde.get(fundament.rechnung.id)
    if befund is None or not befund.bereit:
        return leer([])
    g = befund.geometrie

    def wert(kurz: str) -> float:
        d = fundament.definitionen.get(kurz)
        return loesung.werte[d.id].groesse.si if d is not None and d.id in loesung.werte else 0.0

    eintrag = teil.eintrag
    return {
        "streifen": g.streifen,
        "form": g.form.value,
        "schnitt": _schnitt(g),
        "grundriss": _grundriss(g),
        "stuetze": {"rund": g.rund, "c_x": g.c_x, "c_y": g.c_y},
        "auflast": wert("h_A"),
        "baugrund": _baugrund(aufbau, kennung),
        "schnitte": _schnitte(g, befund, d_der_platte(wert("h_P"), wert("c_u"), wert("phi_P"))
                              if g.form is Form.VERTIEFUNG else 0.0),
        "faelle": _faelle(befund, g.streifen),
        "gebunden": [{"kennung": k, "liste": b.liste, "name": b.name}
                     for k, b in eintrag.gebunden().items()],
        "legende": _legende(g, befund),
        "meldungen": [],
    }


def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Ohne Befund: nichts zu zeichnen, nur, warum (:func:`opencivil.web.zeichendaten.unfertig`)."""
    return {"streifen": False, "form": "", "schnitt": None, "grundriss": None, "stuetze": None,
            "auflast": 0.0, "baugrund": None, "schnitte": None, "faelle": [], "gebunden": [],
            "legende": [], "meldungen": meldungen}


# ===========================================================================
# Die Form
# ===========================================================================


def _seite_mit_platte(g: Geometrie, seite: int) -> bool:
    """Ob auf der Seite ``seite`` (+1, −1) in x eine Bodenplatte liegt."""
    if g.form is not Form.VERTIEFUNG:
        return False
    if not g.streifen:
        return True
    return g.platte_plus if seite > 0 else g.platte_minus


def _schnitt(g: Geometrie) -> Dict[str, Any]:
    """
    Der Schnitt durch die Achse in x: der Umriss des Betons von der Sohle,
    z nach oben -- die Platte daneben je Seite als ihre Unterkante und
    Oberkante ab dem Rand der Vertiefung.
    """
    rand, h = g.B_x / 2.0, g.h
    if g.form is Form.ANZUG:
        absatz = g.c_x / 2.0 + g.a_A
        umriss = [(-rand, 0.0), (rand, 0.0), (rand, g.h_R), (absatz, h), (-absatz, h),
                  (-rand, g.h_R)]
    elif g.form is Form.TROG:
        oben = rand + g.u
        umriss = [(-rand, 0.0), (rand, 0.0), (oben, h), (-oben, h)]
    elif g.form is Form.VERTIEFUNG:
        unterkante = h - g.h_P
        rechts = ([(rand, 0.0), (rand + g.u, unterkante), (rand + g.u, h)]
                  if _seite_mit_platte(g, 1) else [(rand, 0.0), (rand, h)])
        links = ([(-rand - g.u, h), (-rand - g.u, unterkante), (-rand, 0.0)]
                 if _seite_mit_platte(g, -1) else [(-rand, h), (-rand, 0.0)])
        umriss = [*rechts, *links]
    else:
        umriss = [(-rand, 0.0), (rand, 0.0), (rand, h), (-rand, h)]
    platte = [{"seite": seite, "von": seite * (rand + g.u), "unten": h - g.h_P, "oben": h}
              for seite in (-1, 1) if _seite_mit_platte(g, seite)]
    return {"umriss": [list(p) for p in umriss], "platte": platte, "h": h}


def _grundriss(g: Geometrie) -> Dict[str, Any]:
    """
    Der Grundriss, um die Achse: die Sohle, oben der Umriss -- am Trog und
    in der Vertiefung breiter --, beim Anzug der ebene Absatz um die Stütze.
    Der Streifen gilt je Meter: y ist dort seine Länge, und gezeichnet wird
    ein Stück.
    """
    absatz = ([g.c_x + 2.0 * g.a_A, g.c_y + 2.0 * g.a_A] if g.form is Form.ANZUG else None)
    links = g.B_x / 2.0 + (g.u if _seite_mit_platte(g, -1) or g.form is Form.TROG else 0.0)
    rechts = g.B_x / 2.0 + (g.u if _seite_mit_platte(g, 1) or g.form is Form.TROG else 0.0)
    oben_y = g.breite_oben(Richtung.Y) / 2.0
    return {"sohle": [g.B_x, g.B_y], "oben": [-links, rechts, -oben_y, oben_y],
            "absatz": absatz}


def _baugrund(aufbau: Aufbau, kennung: str) -> Dict[str, Any]:
    """
    Terrain, Grundwasser und Schichten, in z von der Sohle nach oben: das
    Terrain in z = t, das Grundwasser in t − t_1, jede Schicht von bis.
    """
    eintrag = aufbau.teile[kennung].eintrag
    # Liest, was das Bauen schon las: es ging, sonst gaebe es den Befund nicht.
    grenzen = baugrund_lesen(eintrag, aufbau, ort_von(eintrag))
    t = grenzen.t
    return {
        "t": t, "wasser": t - grenzen.profil.t_w,
        "schichten": [{"name": s.name, "boden": boden.name, "oben": t - oben, "unten": t - unten}
                      for (s, boden), (oben, unten) in zip(grenzen.schichten,
                                                           grenzen.profil.grenzen)],
        "sohle_im_boden": eintrag.schichten[grenzen.unter_der_sohle].name,
    }


# ===========================================================================
# Die Schnitte der Nachweise
# ===========================================================================


def _schnitte(g: Geometrie, befund: Fundamentbefund, d_P: float) -> Dict[str, Any]:
    """
    Wo die Nachweise schneiden: Biegung und Querkraft als Abstand von der
    Achse, je Richtung -- auf beiden Seiten --, das Durchstanzen als
    geschlossene Vielecke um die Stütze, in der Bodenplatte ihr Schnitt.
    """
    bew = befund.bewehrung
    richtungen = (Richtung.X,) if g.streifen else (Richtung.X, Richtung.Y)
    heraus: Dict[str, Any] = {
        "biegung": {r.value: [s for s, _ in schnitte.biegestellen(g, r)] for r in richtungen},
        "querkraft": {r.value: schnitte.querkraftstellen(g, r, lambda h_s, r=r: bew.d(r, h_s))
                      for r in richtungen},
        "durchstanzen": [], "platte": None, "platte_x": [],
    }
    if not g.streifen:
        heraus["durchstanzen"] = [_punkte(s.polygon)
                                  for s in schnitte.rundschnitte(g, bew.d_mittel)]
    if g.form is Form.VERTIEFUNG and d_P > 0.0:
        if g.streifen:
            x_V = schnitte.schnitt_der_platte_am_streifen(g, d_P)
            heraus["platte_x"] = [seite * x_V for seite in (-1, 1) if _seite_mit_platte(g, seite)]
        else:
            kandidat = schnitte.schnitt_in_der_platte(g, d_P)
            if kandidat is not None:
                heraus["platte"] = _punkte(kandidat.umschlossen)
    return heraus


def _punkte(polygon) -> List[List[float]]:
    """Die Ecken eines Schnitts, auf den Zehntelmillimeter -- fürs Bild genug."""
    return [[round(x, 4), round(y, 4)] for x, y in polygon]


# ===========================================================================
# Die Pressung
# ===========================================================================


def _verlauf(p: Pressung) -> List[List[float]]:
    """
    Die Pressung längs x in y = 0, in kN/m²: an den Rändern der Sohle und,
    wo die Fuge zu klaffen beginnt, dort -- dazwischen ist sie gerade.
    """
    rand = p.B_x / 2.0
    xs = [-rand, rand]
    if p.k_x != 0.0:
        null = -p.sigma_0 / p.k_x
        if -rand < null < rand:
            xs.insert(1, null)
    return [[x, p.sigma(x, 0.0) / 1e3] for x in xs]


def _faelle(befund: Fundamentbefund, streifen: bool) -> List[Dict[str, Any]]:
    """
    Je Kombination und Gewicht: Name, die Kräfte an der Sohle in kN und
    kNm -- am Streifen je Meter --, die Pressung längs x, die gedrückte
    Fläche und je Ecke der Sohle x, y und die Pressung dort, null, wo die
    Fuge klafft. Ohne Gleichgewicht -- die Resultierende ausserhalb der
    Sohle -- keine Pressung.
    """
    heraus = []
    for fall in befund.faelle:
        for faktor, s in fall.sohle.items():
            p = fall.pressungen.get(faktor)
            heraus.append({
                "name": verbunden((fall.name, faktor.beschriftung), " – "),
                "kombination": fall.name, "art": fall.kombination.art.value,
                "faktor": faktor.value,
                "N": s.N / 1e3, "M_x": s.M_x / 1e3, "M_y": s.M_y / 1e3,
                "verlauf": _verlauf(p) if p is not None else [],
                "gedrueckt": [list(q) for q in p.gedrueckt()] if p is not None else [],
                "ecken": ([[x, y, p.sigma(x, y) / 1e3] for x, y in p.sohle]
                          if p is not None else []),
                "groesste": p.maximum / 1e3 if p is not None else None,
                "legende": _fallzeile(fall.name, faktor.beschriftung, s.N, p, streifen),
            })
    return heraus


def _fallzeile(name: str, faktor: str, N: float, p: Optional[Pressung],
               streifen: bool) -> List[dict]:
    """Die Zeile der gezeigten Kombination: N an der Sohle und die grösste Pressung."""
    kraft = KN_PRO_M if streifen else KN
    if p is None:
        return zeile(T("{name}, {faktor}: {N} – die Resultierende liegt nicht innerhalb der "
                       "Sohle, keine Pressung.", name=name, faktor=faktor,
                       N=zahlformel("N", N, kraft, 0)))
    return zeile(T("{name}, {faktor}: {N}, {sigma}", name=name, faktor=faktor,
                   N=zahlformel("N", N, kraft, 0),
                   sigma=zahlformel(r"\sigma_{max}", p.maximum, KN_PRO_M2, 0)))


def _legende(g: Geometrie, befund: Fundamentbefund) -> List[list]:
    """
    Die Zeilen, die für jede Kombination gelten: was die Schnitte zeigen,
    beim Anzug auch die auf der Schräge, in der Bodenplatte ihr Schnitt,
    am Streifen die Länge.
    """
    zeilen = [zeile(T("Gestrichelt die Schnitte der Biegung, strichpunktiert die der Querkraft; "
                      "die Pressung mit dem Gewicht von Fundament und Auflast."))]
    if not g.streifen:
        zeilen.append(zeile(T("Im Grundriss die Nachweisschnitte des Durchstanzens, der erste d_v/2 "
                              "um die Stütze.")))
    if g.form is Form.ANZUG:
        zeilen.append(zeile(T("Auf der Schräge wird weiter geschnitten: im Schnitt kurze Striche an "
                              "ihr, im Grundriss zart die weiteren Nachweisschnitte.")))
    if g.form is Form.VERTIEFUNG:
        zeilen.append(zeile(T("In der Bodenplatte ihr Schnitt, 0.5·d_v innerhalb der Vertiefung, wo "
                              "die Platte einspringt.")))
    if g.streifen:
        zeilen.append(zeile(T("Streifen, senkrecht zum Schnitt unendlich lang: Kräfte und "
                              "Pressung je Meter.")))
    return zeilen

