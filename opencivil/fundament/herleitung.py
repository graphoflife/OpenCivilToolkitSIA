"""
opencivil/fundament/herleitung.py -- was die Rechnung des Fundaments aufschreibt.

VERANTWORTUNG:
Die Herleitung der Prozedur (:attr:`~.bauteil.Betonfundament.rechnung`): Volumen
und Gewicht je Form, je Kombination die Kräfte an der Sohle mit jedem
Lastbeiwert, ihre Ausmitte und die Pressung -- eben im Kern, als Dreieck auf
einer Achse, zweiachsig klaffend aus dem Gleichgewicht über der gedrückten
Fläche. Dazu, was die Nachweise teilen: die Zeilen der Pressung
(:func:`pressung_schreiben`).

Jede Formel rechnet mit den Zahlen, die sie zeigt, dasselbe wie der Code
(``tests/test_fundament.py``, wie im Schnappschuss).
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Dict, Optional, Tuple

from opencivil.core.einheiten import KN, KN_PRO_M, KN_PRO_M2, KNM, KNM_PRO_M, M, M2, M3, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.fundament.geometrie import Form, Geometrie
from opencivil.fundament.pressung import REFERENZ_EBEN, REFERENZ_STEIFIGKEIT, Pressung

if TYPE_CHECKING:
    from opencivil.core.berechnung import Eingaben
    from opencivil.fundament.bauteil import Betonfundament, Fundamentbefund, Lastfall

#: Die Pressung, wo die Fuge einachsig klafft: das Dreieck des Buchs.
REFERENZ_DREIECK = "Kap. 11.4"


def einheiten(streifen: bool) -> Tuple:
    """Kraft und Moment: beim Streifen je Meter."""
    return (KN_PRO_M, KNM_PRO_M) if streifen else (KN, KNM)


def kraft(w: Zwischenwerte, name: str, symbol: str, si: float, streifen: bool,
          stellen: int = 1) -> Wert:
    return w.wert(name, symbol, Groesse.aus_si(si, einheiten(streifen)[0]), stellen)


def moment(w: Zwischenwerte, name: str, symbol: str, si: float, streifen: bool,
           stellen: int = 1) -> Wert:
    return w.wert(name, symbol, Groesse.aus_si(si, einheiten(streifen)[1]), stellen)


def meter(w: Zwischenwerte, name: str, symbol: str, si: float, stellen: int = 3) -> Wert:
    return w.wert(name, symbol, Groesse.aus_si(si, M), stellen)


def pressung(w: Zwischenwerte, name: str, symbol: str, si: float) -> Wert:
    return w.wert(name, symbol, Groesse.aus_si(si, KN_PRO_M2), 1)


def stuetze(e: "Eingaben", r_x: bool) -> Wert:
    """Die Breite der Stütze in x oder y -- bei einer runden ihr Durchmesser."""
    if e.hat("D"):
        return e["D"]
    return e["c_x"] if r_x else e["c_y"]


# ===========================================================================
# Form und Gewicht
# ===========================================================================


def _anzug_teile(p: Protokoll, w: Zwischenwerte, e: "Eingaben", r_x: bool) -> Tuple[Wert, Wert]:
    """Am Anzug je Richtung: p, wie weit die ebene Oberseite reicht, und L, die Länge der Schräge."""
    k = "x" if r_x else "y"
    B = e["B_x"] if r_x else e["B_y"]
    c = stuetze(e, r_x)
    a_A = e["a_A"]
    p_wert = meter(w, f"p_{k}", f"p_{k}", c.groesse.si / 2.0 + a_A.groesse.si)
    p.formel(p_wert, r"\frac{@c}{2} + @a_A", {"c": c, "a_A": a_A},
             titel=T("Ebene Oberseite ab der Achse"), name="Ebene Oberseite des Anzugs")
    L = meter(w, f"L_{k}", f"L_{k}", B.groesse.si / 2.0 - p_wert.groesse.si)
    p.formel(L, r"\frac{@B}{2} - @p", {"B": B, "p": p_wert}, titel=T("Länge der Schräge"),
             name="Länge der Schräge des Anzugs")
    return p_wert, L


def _u_schreiben(p: Protokoll, w: Zwischenwerte, e: "Eingaben", g: Geometrie) -> Optional[Wert]:
    """Was eine geneigte Seite oben mehr ausgreift: u = Höhe/tan α -- senkrecht nichts."""
    if not g.geneigt:
        return None
    u = meter(w, "u", "u", g.u)
    if g.form is Form.TROG:
        p.formel(u, r"\frac{@h}{\tan @alpha}", {"h": e["h"], "alpha": e["alpha"]},
                 titel=T("Ausgriff der geneigten Seite"), name="Ausgriff der geneigten Seite")
    else:
        p.formel(u, r"\frac{@h - @h_P}{\tan @alpha}",
                 {"h": e["h"], "h_P": e["h_P"], "alpha": e["alpha"]},
                 titel=T("Ausgriff der geneigten Seite"), name="Ausgriff der geneigten Seite")
    return u


def volumen_schreiben(p: Protokoll, w: Zwischenwerte, e: "Eingaben", g: Geometrie) -> Wert:
    """Das Volumen des Betons -- beim Streifen sein Querschnitt, je Meter."""
    streifen = g.streifen
    einheit = M2 if streifen else M3
    V = w.wert("V_F", "A_F" if streifen else "V_F", Groesse.aus_si(g.volumen, einheit), 3)
    titel = T("Querschnitt des Fundaments") if streifen else T("Volumen des Fundaments")
    # Im Notizbuch gilt je Seite eine Grösse: beim Streifen heisst die Formel
    # darum «Querschnittsfläche des Fundaments», sonst «Volumen».
    B_x, h = e["B_x"], e["h"]
    u = _u_schreiben(p, w, e, g)
    if g.form is Form.QUADER or (g.form is Form.VERTIEFUNG and u is None):
        if streifen:
            p.formel(V, r"@B \cdot @h", {"B": B_x, "h": h}, titel=titel,
                     name="Querschnittsfläche des Fundaments")
        else:
            p.formel(V, r"@B_x \cdot @B_y \cdot @h", {"B_x": B_x, "B_y": e["B_y"], "h": h},
                     titel=titel, name="Volumen")
        return V
    if g.form is Form.ANZUG:
        h_R = e["h_R"]
        px, Lx = _anzug_teile(p, w, e, True)
        if streifen:
            p.formel(V, r"@B \cdot @h - \left(@h - @h_R\right) \cdot @L",
                     {"B": B_x, "h": h, "h_R": h_R, "L": Lx}, titel=titel,
                     name="Querschnittsfläche des Fundaments")
            return V
        py, Ly = _anzug_teile(p, w, e, False)
        p.formel(V, r"@B_x \cdot @B_y \cdot @h - \left(@h - @h_R\right) \cdot \left[2 \cdot "
                 r"\left(@p_x \cdot @L_y + @p_y \cdot @L_x\right) + \frac{8}{3} \cdot @L_x "
                 r"\cdot @L_y\right]",
                 {"B_x": B_x, "B_y": e["B_y"], "h": h, "h_R": h_R, "p_x": px, "p_y": py,
                  "L_x": Lx, "L_y": Ly},
                 titel=titel, name="Volumen")
        p.text(T("Die Oberseite ist ein Walmdach: an jedem Punkt fällt sie in der Richtung, in "
                 "der sie steiler ist."))
        return V
    if g.form is Form.TROG:
        if streifen:
            p.formel(V, r"@h \cdot \left(@B + @u\right)", {"h": h, "B": B_x, "u": u},
                     titel=titel, name="Querschnittsfläche des Fundaments")
        else:
            p.formel(V, r"\frac{@h}{6} \cdot \left[@B_x \cdot @B_y + 4 \cdot \left(@B_x + @u\right)"
                     r" \cdot \left(@B_y + @u\right) + \left(@B_x + 2 \cdot @u\right) \cdot "
                     r"\left(@B_y + 2 \cdot @u\right)\right]",
                     {"h": h, "B_x": B_x, "B_y": e["B_y"], "u": u}, titel=titel, name="Volumen")
        return V
    # Vertiefung mit geneigten Seiten: der Stumpf bis zur Unterkante der Platte, darüber die Platte.
    h_P = e["h_P"]
    if streifen:
        seiten = g.seiten_mit_platte
        if seiten == 2:
            p.formel(V, r"\left(@h - @h_P\right) \cdot \left(@B + @u\right) + \left(@B + 2 \cdot "
                     r"@u\right) \cdot @h_P", {"h": h, "h_P": h_P, "B": B_x, "u": u},
                     titel=titel, name="Querschnittsfläche des Fundaments")
        else:
            p.formel(V, r"\left(@h - @h_P\right) \cdot \left(@B + \frac{@u}{2}\right) + "
                     r"\left(@B + @u\right) \cdot @h_P", {"h": h, "h_P": h_P, "B": B_x, "u": u},
                     titel=titel, name="Querschnittsfläche des Fundaments")
        return V
    p.formel(V, r"\frac{@h - @h_P}{6} \cdot \left[@B_x \cdot @B_y + 4 \cdot \left(@B_x + @u\right)"
             r" \cdot \left(@B_y + @u\right) + \left(@B_x + 2 \cdot @u\right) \cdot \left(@B_y + "
             r"2 \cdot @u\right)\right] + \left(@B_x + 2 \cdot @u\right) \cdot \left(@B_y + 2 \cdot"
             r" @u\right) \cdot @h_P",
             {"h": h, "h_P": h_P, "B_x": B_x, "B_y": e["B_y"], "u": u}, titel=titel,
             name="Volumen")
    return V


def gewicht_schreiben(p: Protokoll, w: Zwischenwerte, e: "Eingaben", f: "Betonfundament",
                      b: "Fundamentbefund") -> Wert:
    """Gewicht von Fundament und Auflast; zurück kommt die Summe G."""
    g = b.geometrie
    streifen = g.streifen
    p.titel(T("Form und Gewicht"))
    if g.form is Form.VERTIEFUNG:
        if g.seiten_mit_platte == 1:
            p.text(T("Zur Vertiefung zählt, was über ihrem Umriss an der Unterkante der Platte "
                     "liegt; die Platte liegt auf der Seite +x."))
        else:
            p.text(T("Zur Vertiefung zählt, was über ihrem Umriss an der Unterkante der Platte "
                     "liegt, die Platte darüber eingeschlossen."))
    A = w.wert("A", "A", Groesse.aus_si(g.A, M2), 2)
    if streifen:
        p.formel(A, r"@B \cdot 1\,\mathrm{m}", {"B": e["B_x"]}, titel=T("Sohle, je Meter"),
                 name="Fläche der Sohle")
    else:
        p.formel(A, r"@B_x \cdot @B_y", {"B_x": e["B_x"], "B_y": e["B_y"]},
                 titel=T("Fläche der Sohle"), name="Fläche der Sohle")
    V = volumen_schreiben(p, w, e, g)
    G_F = kraft(w, "G_F", "G_F", b.G_F, streifen)
    p.formel(G_F, r"@rho \cdot @g \cdot @V", {"rho": e["rho_sb"], "g": e["g"], "V": V},
             titel=T("Gewicht des Fundaments"), name="Gewicht des Fundaments")
    if not e.hat("h_A"):
        p.text(T("Die Vertiefung liegt im Gebäude: Über ihr liegt kein Boden, das Gewicht ist das "
                 "des Fundaments."))
        return G_F
    V_A = w.wert("V_A", "A_A" if streifen else "V_A", Groesse.aus_si(b.V_A, M2 if streifen else M3),
                 3)
    if g.form is Form.VERTIEFUNG:
        p.formel(V_A, r"@h_A \cdot \frac{@B - @c}{2}", {"h_A": e["h_A"], "B": e["B_x"],
                                                        "c": e["c_x"]},
                 titel=T("Auflast nur ausserhalb der Wand, auf der Seite ohne Platte"),
                 name="Querschnittsfläche der Auflast")
    elif g.form is Form.ANZUG:
        p.formel(V_A, r"@h_A \cdot \left(@A_o - @A_c\right) + \left(@A \cdot @h - @V\right)",
                 {"h_A": e["h_A"], "A_o": A, "A_c": _stuetzenflaeche(w, g), "A": A,
                  "h": e["h"], "V": V},
                 titel=T("Auflast: über dem Fundament und auf der Schräge bis zur Höhe an der "
                         "Stütze"),
                 name="Querschnittsfläche der Auflast" if streifen else "Volumen der Auflast")
    else:
        A_o = w.wert("A_o", "A_o", Groesse.aus_si(g.A_oben, M2), 2)
        if g.A_oben != g.A:
            p.wert(A_o, titel=T("Fläche oben"))
        p.formel(V_A, r"@h_A \cdot \left(@A_o - @A_c\right)",
                 {"h_A": e["h_A"], "A_o": A_o if g.A_oben != g.A else A,
                  "A_c": _stuetzenflaeche(w, g)},
                 titel=T("Auflast über dem Fundament, ohne die Stütze"),
                 name="Querschnittsfläche der Auflast" if streifen else "Volumen der Auflast")
    G_A = kraft(w, "G_A", "G_A", b.G_A, streifen)
    p.formel(G_A, r"@gamma_A \cdot @V_A", {"gamma_A": e["gamma_A"], "V_A": V_A},
             titel=T("Gewicht der Auflast"), name="Gewicht der Auflast")
    G = kraft(w, "G", "G", b.G, streifen)
    p.formel(G, r"@G_F + @G_A", {"G_F": G_F, "G_A": G_A}, titel=T("Gewicht an der Sohle"),
             name="Gewicht an der Sohle")
    if b.M_G != 0.0:
        M_G = moment(w, "M_G", "M_G", b.M_G, streifen)
        p.wert(M_G, titel=T("Moment des Gewichts um die Mitte der Sohle: Platte und Auflast liegen "
                            "je nur auf einer Seite"))
    return G


def _stuetzenflaeche(w: Zwischenwerte, g: Geometrie) -> Wert:
    """Was die Stütze oder Wand von der Auflast wegnimmt -- beim Streifen je Meter."""
    return w.wert("A_c", "A_c", Groesse.aus_si(g.A_stuetze, M2), 3)


# ===========================================================================
# Die Sohle je Kombination
# ===========================================================================


def pressung_schreiben(p: Protokoll, w: Zwischenwerte, druck: Optional[Pressung], *, N: Wert,
                       M_x: Wert, M_y: Optional[Wert], B_x: Wert, B_y: Optional[Wert],
                       index: str = "", kurz: str = "sigma") -> Optional[Wert]:
    """
    Die Pressung unter der Sohle mit ihren Zeilen: im Kern Trapez, auf einer
    Achse ausserhalb das Dreieck, zweiachsig klaffend das Ergebnis des
    Gleichgewichts. Zurück kommt die grösste -- ``None`` ohne Gleichgewicht.
    ``index`` kommt vor «max» und «min» in den Index: «N» gibt σ_{N,max}.
    """
    if druck is None:
        p.warnung(T("Die Resultierende liegt nicht innerhalb der Sohle: Das Fundament ist nicht "
                    "im Gleichgewicht."))
        return None
    vor = f"{index}," if index else ""
    hoch = pressung(w, f"{kurz}_max", rf"\sigma_{{{vor}max}}", druck.maximum)
    streifen = B_y is None
    einachsig = streifen or M_y is None or M_y.groesse.si == 0.0 or M_x.groesse.si == 0.0
    if not druck.klafft:
        if streifen:
            vorlage = r"\frac{@N}{@B} + \frac{6 \cdot \left|@M_x\right|}{@B^{2}}"
            eingaben: Dict[str, Wert] = {"N": N, "B": B_x, "M_x": M_x}
        else:
            vorlage = (r"\frac{@N}{@B_x \cdot @B_y} + \frac{6 \cdot \left|@M_x\right|}{@B_y \cdot"
                       r" @B_x^{2}} + \frac{6 \cdot \left|@M_y\right|}{@B_x \cdot @B_y^{2}}")
            eingaben = {"N": N, "B_x": B_x, "B_y": B_y, "M_x": M_x, "M_y": M_y}
        p.formel(hoch, vorlage, eingaben, titel=T("Grösste Pressung"), referenz=REFERENZ_EBEN,
                 name="Grösste Pressung im Kern")
        tief = pressung(w, f"{kurz}_min", rf"\sigma_{{{vor}min}}", druck.minimum)
        p.formel(tief, vorlage.replace(" + \\frac{6", " - \\frac{6"), eingaben,
                 titel=T("Kleinste Pressung"), referenz=REFERENZ_EBEN,
                 name="Kleinste Pressung im Kern")
        return hoch
    if einachsig:
        x_achse = streifen or M_y is None or M_y.groesse.si == 0.0
        M, B, quer = (M_x, B_x, B_y) if x_achse else (M_y, B_y, B_x)
        if streifen:
            p.formel(hoch, r"\frac{2 \cdot @N}{3 \cdot \left(\frac{@B}{2} - \frac{\left|@M"
                     r"\right|}{@N}\right)}", {"N": N, "B": B, "M": M},
                     titel=T("Grösste Pressung: die Fuge klafft, ein Dreieck"),
                     referenz=REFERENZ_DREIECK, name="Grösste Pressung bei klaffender Fuge")
        else:
            p.formel(hoch, r"\frac{2 \cdot @N}{3 \cdot @Bq \cdot \left(\frac{@B}{2} - "
                     r"\frac{\left|@M\right|}{@N}\right)}", {"N": N, "B": B, "Bq": quer, "M": M},
                     titel=T("Grösste Pressung: die Fuge klafft, ein Dreieck"),
                     referenz=REFERENZ_DREIECK, name="Grösste Pressung bei klaffender Fuge")
    else:
        p.wert(hoch, titel=T("Grösste Pressung: die Fuge klafft zweiachsig – die Ebene hält N und "
                             "beide Momente über der gedrückten Fläche"), referenz=REFERENZ_EBEN)
    A_c = w.wert(f"A_{kurz}", rf"A_{{c,{index}}}" if index else r"A_{c}",
                 Groesse.aus_si(druck.A_gedrueckt, M2), 2)
    p.wert(A_c, titel=T("Gedrückte Fläche der Sohle"))
    return hoch


def steifigkeit_schreiben(p: Protokoll, K: Wert, e: "Eingaben", d: Wert, l: Wert) -> None:
    """Die Zeile der relativen Steifigkeit (:func:`~.pressung.steifigkeit`), mit E_cm und M_E."""
    p.formel(K, r"\frac{1}{12} \cdot \frac{@E}{@M_E} \cdot \left(\frac{@d}{@l}\right)^{3}",
             {"E": e["E_cm"], "M_E": e["M_E"], "d": d, "l": l},
             titel=T("Relative Steifigkeit"), referenz=REFERENZ_STEIFIGKEIT,
             name="Relative Steifigkeit")


def rechnung_schreiben(f: "Betonfundament", b: "Fundamentbefund", e: "Eingaben",
                       p: Protokoll) -> None:
    """Die ganze Herleitung der Prozedur."""
    w = Zwischenwerte(f.rechnung.id)
    G = gewicht_schreiben(p, w, e, f, b)
    for fall in b.faelle:
        _fall_schreiben(p, f, b, fall, e, G)


def _fall_schreiben(p: Protokoll, f: "Betonfundament", b: "Fundamentbefund", fall: "Lastfall",
                    e: "Eingaben", G: Wert) -> None:
    from opencivil.fundament.bauteil import Lastfaktor

    g = b.geometrie
    streifen = g.streifen
    k = fall.kombination
    w = Zwischenwerte(f"{f.rechnung.id}.{k.kennung}")
    p.titel(T("Sohle – {name} ({art})", name=k.name, art=k.art.beschriftung), ebene=3)
    N = kraft(w, "N", "N_d", k.N.si, streifen)
    p.wert(N, titel=T("Last der Stütze oder Wand"))
    B_x, B_y = e["B_x"], None if streifen else e["B_y"]
    M_x = _sohlmoment(p, w, e, k.M_x.si, k.V_x.si, "x", streifen, g.h)
    M_y = None if streifen else _sohlmoment(p, w, e, k.M_y.si, k.V_y.si, "y", streifen, g.h)
    p.text(T("Im Beton zählen nur die Lasten der Stütze: Gewicht und Auflast drücken "
             "gleichmässig und heben sich mit ihrer Pressung auf."))
    pressung_schreiben(p, w, fall.beton, N=N, M_x=M_x, M_y=M_y, B_x=B_x, B_y=B_y,
                       index="N", kurz="sigma_N")
    for faktor, s in fall.sohle.items():
        wf = Zwischenwerte(f"{f.rechnung.id}.{k.kennung}.{faktor.value}")
        p.text(faktor.an_der_sohle)
        if faktor is Lastfaktor.GEBRAUCH:
            N_S = kraft(wf, "N_S", "N_S", s.N, streifen)
            p.formel(N_S, r"@N + @G", {"N": N, "G": G}, titel=T("Normalkraft an der Sohle"),
                     name="Normalkraft an der Sohle")
        else:
            gamma = e[faktor.feld]
            N_S = kraft(wf, "N_S", "N_S", s.N, streifen)
            p.formel(N_S, r"@N + @gamma \cdot @G", {"N": N, "gamma": gamma, "G": G},
                     titel=T("Normalkraft an der Sohle"), name="Normalkraft an der Sohle")
        M_xS = M_x
        if b.M_G != 0.0:
            M_xS = moment(wf, "M_xS", "M_{x,S}", s.M_x, streifen)
            p.wert(M_xS, titel=T("Moment an der Sohle, mit dem Moment des Gewichts"))
        if s.N > 0.0:
            e_x = meter(wf, "e_x", "e" if streifen else "e_x", s.M_x / s.N)
            p.formel(e_x, r"\frac{@M}{@N}", {"M": M_xS, "N": N_S}, titel=T("Ausmitte"),
                     name="Ausmitte an der Sohle")
            if not streifen:
                e_y = meter(wf, "e_y", "e_y", s.M_y / s.N)
                p.formel(e_y, r"\frac{@M}{@N}", {"M": M_y, "N": N_S}, titel=T("Ausmitte"),
                         name="Ausmitte an der Sohle")
        pressung_schreiben(p, wf, fall.pressungen[faktor], N=N_S, M_x=M_xS, M_y=M_y, B_x=B_x,
                           B_y=B_y)
        if faktor is Lastfaktor.GEBRAUCH:
            mittel = pressung(wf, "sigma_m", r"\sigma_m", s.sigma_m)
            if streifen:
                p.formel(mittel, r"\frac{@N}{@B}", {"N": N_S, "B": B_x},
                         titel=T("Mittlere Pressung, für die Setzung"), name="Mittlere Pressung")
            else:
                p.formel(mittel, r"\frac{@N}{@B_x \cdot @B_y}", {"N": N_S, "B_x": B_x, "B_y": B_y},
                         titel=T("Mittlere Pressung, für die Setzung"), name="Mittlere Pressung")


def _sohlmoment(p: Protokoll, w: Zwischenwerte, e: "Eingaben", M_si: float, V_si: float, k: str,
                streifen: bool, h: float) -> Wert:
    """Das Moment der Stütze an der Sohle: ``M + V·h``."""
    M = moment(w, f"M_{k}", "M" if streifen else f"M_{k}", M_si, streifen)
    V = kraft(w, f"V_{k}", "V" if streifen else f"V_{k}", V_si, streifen)
    zeichen = "M_S" if streifen else f"M_{{{k},S}}"
    M_S = moment(w, f"M_{k}S", zeichen, M_si + V_si * h, streifen)
    if V_si == 0.0:
        p.wert(M_S, titel=T("Moment an der Sohle"))
        return M_S
    p.formel(M_S, r"@M + @V \cdot @h", {"M": M, "V": V, "h": e["h"]},
             titel=T("Moment an der Sohle"), name="Moment an der Sohle")
    return M_S
