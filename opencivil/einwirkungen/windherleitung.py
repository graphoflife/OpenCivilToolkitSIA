"""
opencivil/einwirkungen/windherleitung.py -- wie ein Gebäude seine Windlast aufschreibt.

VERANTWORTUNG:
Die Herleitung zu :func:`~opencivil.einwirkungen.wind.rechne`, in dieser
Folge: was angenommen ist; der Staudruck am höchsten Punkt; welche Tabelle
des Anhangs C gilt und ihre Beiwerte; der Druck auf jede Fläche, aussen und
mit dem Innendruck zusammen; die Kräfte auf das ganze Gebäude; die ψ;
zuletzt, was die Rechnung nicht enthält.

EINHEITEN:
Wie im Kern: Längen in m, Drücke in kN/m², Kräfte in kN.
"""

from __future__ import annotations

from typing import Callable, List, Mapping

from opencivil.core.einheiten import KN_PRO_M2, M, M2, Groesse, fest
from opencivil.core.latex import Mathe, Zelle
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.wert import Wert
from opencivil.einwirkungen import schnee, wind
from opencivil.einwirkungen.wind import Beiwertwahl, Windbefund, Windbild
from opencivil.einwirkungen.windbeiwerte import Paar

ANNAHME_KARTE = T(
    "Der Referenzwert des Staudrucks ist in der Karte abgelesen ({stelle}); das Werkzeug kennt "
    "sie nicht und prüft ihn nicht.", stelle=normstelle(wind.SIA_WINDKARTE))

ANNAHME_HOEHE = T(
    "Der Staudruck gilt am höchsten Punkt des Gebäudes und über seine ganze Höhe gleich "
    "({stelle}). Alle Werte sind charakteristisch, ohne Lastbeiwert.",
    stelle=normstelle(wind.SIA_HOEHE))

#: Je Fläche, wie sie heisst -- hinten und vorn, links und rechts wie im Bild.
FLAECHEN = {
    "A": T("Wand links"), "B": T("Wand rechts"), "C": T("Giebel hinten"), "D": T("Giebel vorn"),
    "E": T("Dach links hinten"), "F": T("Dach links vorn"),
    "G": T("Dach rechts hinten"), "H": T("Dach rechts vorn"),
    "m": T("Dachrand m"), "n": T("Dachrand n"), "o": T("Wandrand o"),
}


def richtung(phi: float) -> str:
    """Wie eine Windrichtung heisst: «0°, von links»."""
    if phi == 0.0:
        return T("{phi:g}°, von links", phi=phi)
    if phi == 90.0:
        return T("{phi:g}°, von hinten", phi=phi)
    if phi == 180.0:
        return T("{phi:g}°, von rechts", phi=phi)
    if phi < 90.0:
        return T("{phi:g}°, schräg von links", phi=phi)
    return T("{phi:g}°, schräg von rechts", phi=phi)


def paartext(paar: Paar) -> str:
    """Ein Druck auf zwei Stellen; wo es zwei gibt, beide: «0.10 / −0.10»."""
    oben, unten = (fest(x, 2) for x in paar)
    return oben if oben == unten else f"{oben}\\ /\\ {unten}"


def schreiben(p: Protokoll, befund: Windbefund, basis: str, lasten: Mapping[str, Wert],
              eingaben: Mapping[str, Wert]) -> None:
    """
    Die ganze Herleitung. ``lasten`` sind die Kennzahlen nach Kurzname,
    ``eingaben`` die Zahlen des Gebäudes, wie das Rechenwerk sie liefert.
    """
    if p.still:
        return
    w = Zwischenwerte(basis)
    p.titel(T("Staudruck"), ebene=3)
    p.annahme(ANNAHME_KARTE)
    p.annahme(ANNAHME_HOEHE)
    _staudruck(p, befund, w, lasten, eingaben)
    p.titel(T("Beiwerte"), ebene=3)
    _beiwerte(p, befund)
    p.titel(T("Winddruck auf die Flächen"), ebene=3)
    _druecke(p, befund, w, lasten)
    p.titel(T("Windkräfte auf das ganze Gebäude"), ebene=3)
    _kraefte(p, befund, w, lasten, eingaben)
    p.titel(T("Reduktionsbeiwerte des Winds"), ebene=3)
    for i, psi in enumerate(wind.PSI):
        p.wert(w.zahl(f"psi_{i}", rf"\psi_{i}", psi, stellen=1), referenz=schnee.SIA_PSI)
    p.titel(T("Nicht gerechnet"), ebene=3)
    p.hinweis(T("Nicht dabei sind offene Hallen, Vordächer, Sheddächer und Hochhäuser, die Reibung "
                "längs grosser Flächen, Nachbarbauten und ein Steilabfall neben dem Gebäude."))


def _staudruck(p: Protokoll, befund: Windbefund, w: Zwischenwerte, lasten: Mapping[str, Wert],
               eingaben: Mapping[str, Wert]) -> None:
    """c_h am höchsten Punkt, daraus q_p."""
    gewaehlt = befund.ort.gelaende
    gilt, z = wind.profil(gewaehlt, befund.h)
    if gilt is not gewaehlt:
        p.text(T("Über {grenze:g} m gilt in der Geländekategorie {gewaehlt} das Profil der "
                 "Kategorie {gilt}.", grenze=wind.STADT_BIS, gewaehlt=gewaehlt.beschriftung,
                 gilt=gilt.beschriftung))
    if z > befund.h:
        p.text(T("Unter {z:g} m bleibt der Staudruck in dieser Geländekategorie gleich: "
                 "Gerechnet wird mit dieser Höhe.", z=z))
    c_h = w.zahl("c_h", "c_h", befund.c_h, T("Profilbeiwert"))
    p.formel(c_h, r"1.6 \cdot \left[\left(\frac{@z}{@z_g}\right)^{@alpha} + 0.375\right]^2", {
        "z": w.wert("z", "z", Groesse(z, M), 2),
        "z_g": w.wert("z_g", "z_g", Groesse(gilt.z_g, M), 0),
        "alpha": w.zahl("alpha_r", r"\alpha_r", gilt.alpha_r, stellen=2),
    }, titel=T("Profilbeiwert in der Geländekategorie {gelaende}", gelaende=gilt.beschriftung),
        referenz=wind.SIA_PROFIL, name="Profilbeiwert des Winds")
    q_p0 = eingaben.get("q_p0") or w.wert("q_p0", "q_{p0}", Groesse(befund.ort.q_p0, KN_PRO_M2), 2,
                                          T("Referenzwert des Staudrucks"))
    p.formel(lasten["q_p"], "@c_h \\cdot @q_p0", {"c_h": c_h, "q_p0": q_p0},
             referenz=wind.SIA_STAUDRUCK, name="Staudruck des Winds")


def _je_richtung(befund: Windbefund, flaechen: Mapping[str, str],
                 druck: Callable[[Windbild, str], Paar]) -> List[List[Zelle]]:
    """Je Fläche eine Zeile, je Windrichtung eine Spalte."""
    return [[name, *(Mathe(paartext(druck(bild, f))) for bild in befund.bilder)]
            for f, name in flaechen.items()]


def _kopf(befund: Windbefund) -> List[Zelle]:
    return [T("Fläche"), *(Mathe(rf"\varphi = {bild.phi:.0f}^{{\circ}}") for bild in befund.bilder)]


def _beiwerte(p: Protokoll, befund: Windbefund) -> None:
    """Welche Tabelle gilt, mit beiden Verhältnissen, und ihre Beiwerte."""
    dach, tabelle = befund.dach, befund.tabelle
    p.text(T("Das Gebäude hat h : b : d = {h:.2f} : {b:.2f} : 1. Es gelten die Beiwerte der "
             "Tabelle {nummer} für {form} ({stelle}); zwischen den Tabellen wird nicht gerechnet.",
             h=befund.h / dach.d, b=dach.b / dach.d, nummer=tabelle.nummer,
             form=Beiwertwahl(str(tabelle.nummer)).erklaerung,
             stelle=normstelle(wind.SIA_ANHANG_C)))
    if tabelle.gleichseitig:
        p.text(T("Der Wind von rechts ist der gespiegelte von links."))
    p.tabelle(_kopf(befund), [
        *_je_richtung(befund, FLAECHEN, lambda bild, f: bild.beiwerte.c_pe[f]),
        [T("Innen, undicht: {wo}", wo=befund.undichtheit.beschriftung),
         *(Mathe(paartext(bild.beiwerte.c_pi[befund.undichtheit])) for bild in befund.bilder)],
    ], titel=T("Druckbeiwerte, Druck positiv, Sog negativ"))


def _druecke(p: Protokoll, befund: Windbefund, w: Zwischenwerte,
             lasten: Mapping[str, Wert]) -> None:
    """An einer Fläche vorgerechnet, für alle als Tabelle."""
    bild = befund.bilder[0]
    p.formel(w.wert("q_eA", r"q_{ek,\mathrm{A}}", Groesse(bild.q_e["A"][0], KN_PRO_M2), 2),
             "@c_pe \\cdot @q_p", {
                 "c_pe": w.zahl("c_peA", r"c_{pe,\mathrm{A}}", bild.beiwerte.c_pe["A"][0], stellen=2),
                 "q_p": lasten["q_p"]},
             titel=T("Zum Beispiel: {flaeche}, Wind {richtung}", flaeche=FLAECHEN["A"],
                     richtung=richtung(bild.phi)),
             referenz=wind.SIA_DRUCK, name="Winddruck auf eine Fläche")
    p.tabelle(_kopf(befund), [
        *_je_richtung(befund, FLAECHEN, lambda bild, f: bild.q_e[f]),
        [T("Innen"), *(Mathe(paartext(bild.q_i)) for bild in befund.bilder)],
    ], titel=T("Winddruck aussen und innen, in kN/m²"))
    p.tabelle(_kopf(befund), _je_richtung(befund, FLAECHEN, Windbild.netto),
              titel=T("Aussen weniger innen, in kN/m²: was die Fläche trägt"))
    p.text(T("An den Rändern m, n und o ist der Druck örtlich höher; diese Streifen sind b/10 und "
             "d/10 breit, wo sie liegen, zeigt die Figur zur Tabelle {nummer}. Ihre Kräfte zählen "
             "nicht zu denen der grossen Flächen dazu. Für Ziegel, Scheiben und ihre Befestigung "
             "gilt an ungünstigen Stellen der Beiwert −2.0 ({stelle}).",
             nummer=befund.tabelle.nummer, stelle=normstelle(f"{wind.SIA_ANHANG_C}, Figur 22")))


def _kraefte(p: Protokoll, befund: Windbefund, w: Zwischenwerte, lasten: Mapping[str, Wert],
             eingaben: Mapping[str, Wert]) -> None:
    """Je Richtung der Kraft die grösste vorgerechnet, für alle Winde als Tabelle."""
    p.text(T("Längs einer Achse gilt der Reduktionsfaktor der Wand, die der Wind trifft, schräg der "
             "ungünstigere der beiden; für die Kraft auf das Dach ist er 1.0. Er ist aus dem "
             "Diagramm der Norm abgelesen ({stelle}).", stelle=normstelle(wind.SIA_C_RED)))
    namen = (T("Bezugsfläche b · h"), T("Bezugsfläche: der Giebel"), T("Bezugsfläche b · d"))
    for i, (A, name) in enumerate(zip(befund.A_ref, namen)):
        bild = befund.groesste(i)
        nr = i + 1
        p.formel(lasten[f"Q_{nr}"], r"@c_red \cdot @c_d \cdot @c_f \cdot @q_p \cdot @A", {
            "c_red": w.zahl(f"c_red_{nr}", rf"c_{{red,{nr}}}", bild.c_red if i < 2 else 1.0,
                            T("Reduktionsfaktor"), stellen=2),
            "c_d": eingaben["c_d"],
            "c_f": w.zahl(f"c_f{nr}", f"c_{{f{nr}}}", bild.beiwerte.c_f[i], T("Kraftbeiwert"),
                          stellen=2),
            "q_p": lasten["q_p"],
            "A": w.wert(f"A_{nr}", f"A_{{ref,{nr}}}", Groesse(A, M2), 1, name),
        }, titel=T("{kraft}, Wind {richtung}", kraft=lasten[f"Q_{nr}"].beschreibung,
                   richtung=richtung(bild.phi)),
            referenz=wind.SIA_KRAFT, name="Windkraft auf das Gebäude")
    p.tabelle(
        [T("Wind"), Mathe("c_{red}"), Mathe("Q_{k,1}"), Mathe("Q_{k,2}"), Mathe("Q_{k,3}")],
        [[richtung(bild.phi), Mathe(fest(bild.c_red, 2)), *(Mathe(fest(q, 1)) for q in bild.Q)]
         for bild in befund.bilder],
        titel=T("Kräfte in kN: quer nach rechts, längs nach vorn, nach unten"))
    p.text(T("Sie greifen mindestens 5 % der Gebäudelänge neben der Mitte an und verdrehen das "
             "Gebäude ({stelle}).", stelle=normstelle(wind.SIA_EXZENTRISCH)))
