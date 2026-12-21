"""
opencivil/web/fundamentdaten.py -- was die Oberflaeche von einem Einzel- oder Streifenfundament zeichnet.

VERANTWORTUNG:
Je Fundament die Zahlen von Schnitt und Grundriss, in m und kN: der Umriss
des Betons im Schnitt durch die Achse in x -- mit der Bodenplatte daneben
--, die Stuetze oder Wand, die Auflast, wo sie liegt, der Grundriss, der
Baugrund mit Terrain, Grundwasser und Schichten -- in einer Bodenplatte
ohne Boden über ihr im Gebäude --, die Bewehrung mit ihren Stabenden, die
Schnitte der Nachweise und je Kombination und Gewicht die Pressung unter
der Sohle (``faelle``). Dazu die Legende unter dem Bild
(:mod:`opencivil.web.anzeige`).

Gerechnet wird hier nichts, was nicht der Kern schon weiss: die Schnitte
legen dieselben Funktionen wie die Nachweise
(:func:`~opencivil.fundament.schnitte.biegestellen`,
:func:`~opencivil.fundament.schnitte.querkraftstellen`,
:func:`~opencivil.fundament.schnitte.rundschnitte`), die Pressung ist die
des Befunds, und ihr Verlauf laengs x steht an den Raendern der Sohle und
dort, wo die Fuge zu klaffen beginnt -- dazwischen ist er gerade.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from opencivil.core.einheiten import KN, KN_PRO_M, KN_PRO_M2, MM
from opencivil.core.latex import Mathe
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import stellungen
from opencivil.fundament import schnitte
from opencivil.fundament.bauteil import Betonfundament, Fundamentbefund, Kombinationsart
from opencivil.fundament.gemeinsam import d_der_platte
from opencivil.fundament.geometrie import (
    Form, Geometrie, Plattenseiten, Seiten, Stuetzenform, richtungen,
)
from opencivil.fundament.pressung import Pressung
from opencivil.projekt import Aufbau
from opencivil.projekt.aufbau.fundament import baugrund_lesen
from opencivil.projekt.meldung import ort_von
from opencivil.querschnitt.platte import Richtung
from opencivil.web.anzeige import masszahl, zahlformel, zeile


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

    return {
        "streifen": g.streifen,
        "form": g.form.value,
        "schnitt": _schnitt(g),
        "grundriss": _grundriss(g),
        "stuetze": {"rund": g.rund, "c_x": g.c_x, "c_y": g.c_y},
        "auflast": ({"h": wert("h_A"), "bereiche": [list(b) for b in g.auflast_im_schnitt]}
                    if wert("h_A") > 0.0 and g.auflast_im_schnitt else None),
        "baugrund": _baugrund(aufbau, kennung, g),
        "bewehrung": _bewehrung(g, befund),
        "schnitte": _schnitte(g, befund, d_der_platte(wert("h_P"), wert("c_u"), wert("phi_P"))
                              if g.form is Form.VERTIEFUNG else 0.0),
        "faelle": _faelle(befund, g.streifen),
        "legende": [*_stabzeilen(befund), *_legende(g, befund)],
        "meldungen": [],
    }


def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Ohne Befund: nichts zu zeichnen, nur, warum (:func:`opencivil.web.zeichendaten.unfertig`)."""
    return {"streifen": False, "form": "", "schnitt": None, "grundriss": None, "stuetze": None,
            "auflast": None, "baugrund": None, "bewehrung": [], "schnitte": None, "faelle": [],
            "legende": [], "meldungen": meldungen}


# ===========================================================================
# Die Form
# ===========================================================================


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
                  if g.platte_auf(1) else [(rand, 0.0), (rand, h)])
        links = ([(-rand - g.u, h), (-rand - g.u, unterkante), (-rand, 0.0)]
                 if g.platte_auf(-1) else [(-rand, h), (-rand, 0.0)])
        umriss = [*rechts, *links]
    else:
        umriss = [(-rand, 0.0), (rand, 0.0), (rand, h), (-rand, h)]
    platte = [{"seite": seite, "von": seite * (rand + g.u), "unten": h - g.h_P, "oben": h}
              for seite in (-1, 1) if g.platte_auf(seite)]
    return {"umriss": [list(p) for p in umriss], "platte": platte, "h": h}


def _oben_x(g: Geometrie) -> Tuple[float, float]:
    """Wie weit der Umriss oben in x reicht, links und rechts der Achse -- am Trog und neben der Platte weiter."""
    links = g.B_x / 2.0 + (g.u if g.platte_auf(-1) or g.form is Form.TROG else 0.0)
    rechts = g.B_x / 2.0 + (g.u if g.platte_auf(1) or g.form is Form.TROG else 0.0)
    return -links, rechts


def _grundriss(g: Geometrie) -> Dict[str, Any]:
    """
    Der Grundriss, um die Achse: die Sohle, oben der Umriss -- am Trog und
    in der Vertiefung breiter --, beim Anzug der ebene Absatz um die Stütze.
    Der Streifen gilt je Meter: y ist dort seine Länge, und gezeichnet wird
    ein Stück.
    """
    absatz = ([g.c_x + 2.0 * g.a_A, g.c_y + 2.0 * g.a_A] if g.form is Form.ANZUG else None)
    oben_y = g.breite_oben(Richtung.Y) / 2.0
    return {"sohle": [g.B_x, g.B_y], "oben": [*_oben_x(g), -oben_y, oben_y], "absatz": absatz}


def _baugrund(aufbau: Aufbau, kennung: str, g: Geometrie) -> Dict[str, Any]:
    """
    Terrain, Grundwasser und Schichten, in z von der Sohle nach oben: das
    Terrain in z = t, das Grundwasser in t − t_1, jede Schicht von bis.
    ``innen``: in einer Bodenplatte, von wo bis wo in x das Gebäude ist --
    dort liegt über der Platte kein Boden, ``None`` heisst ohne Ende --, am
    Streifen mit der Platte auf einer Seite ab der Wand, sonst überall.
    """
    eintrag = aufbau.teile[kennung].eintrag
    # Liest, was das Bauen schon las: es ging, sonst gaebe es den Befund nicht.
    grenzen = baugrund_lesen(eintrag, aufbau, ort_von(eintrag))
    t = grenzen.t
    innen = None
    if g.form is Form.VERTIEFUNG:
        wand = g.c_x / 2.0
        innen = [None if g.platte_auf(-1) else -wand, None if g.platte_auf(1) else wand]
    return {
        "t": t, "wasser": t - grenzen.profil.t_w, "innen": innen,
        "schichten": [{"name": s.name, "boden": boden.name, "oben": t - oben, "unten": t - unten}
                      for (s, boden), (oben, unten) in zip(grenzen.schichten,
                                                           grenzen.profil.grenzen)],
    }


# ===========================================================================
# Die Bewehrung
# ===========================================================================


def _bewehrung(g: Geometrie, befund: Fundamentbefund) -> List[Dict[str, Any]]:
    """
    Die Stäbe im Schnitt durch die Achse in x, in m von der Sohle, je mit
    ihrem Durchmesser: die unteren in x als Linie mit ihren Enden, wie die
    Rechnung sie wählt (:class:`~opencivil.fundament.bauteil.Stabende`), die
    in y als Punkte im Abstand s_y; oben, wo es sie gibt, eine Linie unter
    der Oberseite und Punkte im Abstand s_o darunter.
    """
    bew, ende = befund.bewehrung, befund.stabenden.get(Richtung.X)
    if ende is None:
        return []
    phi_x, phi_y = bew.phi[Richtung.X], bew.phi[Richtung.Y]
    z = bew.c_u + bew.davor(Richtung.X) + phi_x / 2.0
    x_e = g.B_x / 2.0 - bew.c_R - phi_x / 2.0
    rechts = [(x_e, z)]
    if ende.schenkel > 0.0:
        rechts.append((x_e, z + ende.schenkel))
    if ende.oben > 0.0:
        rechts.append((x_e - ende.oben, z + ende.schenkel))
    lagen = [{"linie": _punkte([(-x, h) for x, h in reversed(rechts)] + rechts), "phi": phi_x},
             {"punkte": _reihe(g.B_x / 2.0 - bew.c_R - phi_y / 2.0, bew.s[Richtung.Y],
                               lambda x: bew.c_u + bew.davor(Richtung.Y) + phi_y / 2.0),
              "phi": phi_y}]
    if bew.oben:
        links, rechts_oben = _oben_x(g)
        rand = min(-links, rechts_oben) - bew.c_R - bew.phi_o / 2.0
        oberseite = (lambda x: g.hoehe(x) - bew.c_o - bew.phi_o / 2.0)
        knicke = sorted({-rand, rand, *((-g.c_x / 2.0 - g.a_A, g.c_x / 2.0 + g.a_A)
                                       if g.form is Form.ANZUG else ())})
        lagen += [{"linie": _punkte([(x, oberseite(x)) for x in knicke]), "phi": bew.phi_o},
                  {"punkte": _reihe(rand, bew.s_o, lambda x: oberseite(x) - bew.phi_o),
                   "phi": bew.phi_o}]
    return lagen


#: So viele Stäbe zeichnet eine Lage höchstens; dichter ist es im Bild ohnehin eine Linie.
HOECHSTENS_GEZEICHNET = 1000


def _reihe(rand: float, s: float, hoehe) -> List[List[float]]:
    """
    Stäbe im Abstand ``s``, um die Achse, so viele zwischen ±``rand`` Platz
    haben -- je auf ``hoehe(x)``. Sind es mehr als :data:`HOECHSTENS_GEZEICHNET`,
    nur jeder zweite, dritte …: eine Sohle von 1000 km gäbe 142 MB Bild.
    """
    n = int(2.0 * rand / s + 1e-9) + 1 if rand > 0.0 and s > 0.0 else 0
    return _punkte([(x, hoehe(x)) for x in ((i - (n - 1) / 2.0) * s for i in range(0, n, 1 + (n - 1) // HOECHSTENS_GEZEICHNET))])


def _stabzeilen(befund: Fundamentbefund) -> List[list]:
    """
    Je Richtung der unteren Bewehrung eine Zeile der Legende: wie ihre Stäbe
    enden -- am Streifen nur quer, die Längsbewehrung sind Punkte.
    """
    zeilen = []
    for r, ende in befund.stabenden.items():
        stab = Mathe(rf"\varnothing_{r.value} = {masszahl(befund.bewehrung.phi[r], MM, 0)}")
        l_bd = zahlformel("l_{bd}", ende.l_bd, MM, 0)
        if ende.oben > 0.0:
            satz = T("Die Stäbe {stab} sind am Rand aufgebogen und oben weitergeführt, "
                     "{l_o}; {l_bd}.", stab=stab, l_bd=l_bd,
                     l_o=zahlformel("l_o", ende.oben, MM, 0))
        elif ende.schenkel > 0.0:
            satz = T("Die Stäbe {stab} sind am Rand aufgebogen, {l_s}; {l_bd}.", stab=stab,
                     l_bd=l_bd, l_s=zahlformel("l_s", ende.schenkel, MM, 0))
        else:
            satz = T("Die Stäbe {stab} enden gerade: {l_g} bis vor den Rand fassen {l_bd}.",
                     stab=stab, l_bd=l_bd, l_g=zahlformel("l_g", ende.gerade, MM, 0))
        zeilen.append(zeile(satz))
    return zeilen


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
    heraus: Dict[str, Any] = {
        "biegung": {r.value: [s for s, _ in schnitte.biegestellen(g, r)]
                    for r in richtungen(g.streifen)},
        "querkraft": {r.value: schnitte.querkraftstellen(g, r, lambda h_s, r=r: bew.d(r, h_s))
                      for r in richtungen(g.streifen)},
        "durchstanzen": [], "platte": None, "platte_x": [],
    }
    if not g.streifen:
        heraus["durchstanzen"] = [_punkte(s.polygon) for s in befund.rundschnitte]
    if g.form is Form.VERTIEFUNG and d_P > 0.0:
        if g.streifen:
            x_V = schnitte.schnitt_der_platte_am_streifen(g, d_P)
            heraus["platte_x"] = [seite * x_V for seite in (-1, 1) if g.platte_auf(seite)]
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
    Je Kombination und Gewicht: Name, die Pressung längs x, die gedrückte
    Fläche, je Ecke der Sohle x, y und die Pressung dort, null, wo die Fuge
    klafft, und die Zeile der Legende mit N an der Sohle. Ohne
    Gleichgewicht -- die Resultierende ausserhalb der Sohle -- keine
    Pressung.
    """
    heraus = []
    for fall in befund.faelle:
        for faktor, s in fall.sohle.items():
            p = fall.pressungen.get(faktor)
            heraus.append({
                "name": verbunden((fall.name, faktor.beschriftung), " – "),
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


def katalog() -> Dict[str, Any]:
    """
    Die Wahlen eines Einzel- oder Streifenfundaments -- je ein Schalter, die
    Form und ihre Seiten mit Bild --, und wofuer eine Kombination gilt.
    """
    return {
        "formen": stellungen(Form, bild="fundament"),
        "seiten": stellungen(Seiten, bild="fuseiten"),
        "plattenseiten": stellungen(Plattenseiten, bild="plattenseiten"),
        "stuetzenformen": stellungen(Stuetzenform, bild="stuetzenform"),
        "richtungen": stellungen(Richtung),
        "kombinationsarten": stellungen(Kombinationsart),
    }
