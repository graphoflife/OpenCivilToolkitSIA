"""
opencivil/erddruck/herleitung.py -- wie eine Wand ihren Erddruck aufschreibt.

VERANTWORTUNG:
Die Herleitung zu :func:`~opencivil.erddruck.wand.rechne`, in dieser Folge:
was angenommen ist, die Wand und ihre Schichten, die Meldungen; dann die
Beiwerte je Schicht, beim Erdwiderstand mit dem Vergleich zu Caquot-Kérisel;
die Gleitfläche je Schicht und die Ecken des Keils; der Verlauf über die
Tiefe; die Resultierenden je Ursache; die Bemessungswerte; zuletzt, was die
Rechnung nicht enthält: Verdichtungsdruck, Umlagerung, die Verschiebung
und die lotrechten Kräfte beim Erdwiderstand, die tiefere Sohle.

EINHEITEN:
Wie im Kern: Längen in m, Winkel in Grad, Spannungen in kN/m², Kräfte in
kN/m.
"""

from __future__ import annotations

import math
from typing import List, Optional, Sequence, Tuple

from opencivil.core.einheiten import KN_PRO_M, Groesse, fest
from opencivil.core.latex import Mathe, Zelle
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.wert import Wert
from opencivil.core.sprache import T, aufgezaehlt, normstelle, verbunden
from opencivil.erddruck.wand import (
    SIA_KOMPONENTEN, SIA_LASTBEIWERTE, Befund, Erddruckart, Kraefte, Punkt, Resultierende,
    Schichtwerte, Strecke, Wand, Wandreibung, Zugzone,
)
from opencivil.geotechnik import erddruck as regeln
from opencivil.geotechnik.erddruck import Beiwert

#: Was das Werkzeug annimmt, in eigenen Worten.
ANNAHME_SCHNITT = T(
    "Die Wand im Schnitt, je Meter Länge. Die Tiefe z zählt ab dem Kopf der Wand lotrecht nach "
    "unten; die Schichten liegen vom Kopf an waagrecht untereinander, das Gelände beginnt am "
    "Kopf und ist um β geneigt. Die Auflast liegt unbegrenzt und gleichmässig auf dem Gelände, je "
    "Fläche im Grundriss; unter dem Grundwasserspiegel steht das Wasser hydrostatisch.")

ANNAHME_VORZEICHEN = T(
    "α ist positiv, wo der Kopf der Wand über den Boden hängt, β, wo das Gelände von der Wand weg "
    "steigt, δ, wo der Boden an der Wand absinkt ({stelle}). e_h drückt gegen die Wand, e_v ist "
    "positiv, wo der Boden die Wand nach unten zieht.",
    stelle=normstelle("Kap. 9.3.13, Bild 9.3.12 und 9.3.13"))

ANNAHME_EINWIRKUNG = T(
    "Der Erddruck ist eine Einwirkung aus dem Baugrund: gerechnet mit den charakteristischen "
    "Werten des Bodens ({stelle_k}), bemessen mit dem Lastbeiwert der SIA 260 ({stelle_f}). Die "
    "Partialfaktoren γ_φ und γ_c ({tabelle}) gehen darum nicht ein.",
    stelle_k=regeln.SIA_CHARAKTERISTISCH, stelle_f=normstelle("SIA 267:2013, 5.3.3.1"),
    tabelle=normstelle("SIA 267:2013, Tabelle 1"))

ANNAHME_WIDERSTAND = T(
    "Der Erdwiderstand ist ein Widerstand des Baugrunds: gerechnet mit den charakteristischen "
    "Werten des Bodens ({stelle_k}), bemessen mit γ_M ({stelle_m}). Die Partialfaktoren γ_φ und "
    "γ_c ({tabelle}) gehen darum nicht ein.",
    stelle_k=regeln.SIA_CHARAKTERISTISCH, stelle_m=regeln.SIA_WIDERSTAND,
    tabelle=normstelle("SIA 267:2013, Tabelle 1"))

#: Die Spalten der Schichten: Kopf und Stellen; drainiert gelten φ'_k und c'_k, undrainiert s_u,k.
_SPALTEN = ((r"\gamma\ [\mathrm{kN/m^3}]", 1), (r"\gamma_g\ [\mathrm{kN/m^3}]", 1),
            (r"\varphi'_k\ [^\circ]", 1), (r"c'_k\ [\mathrm{kN/m^2}]", 1),
            (r"s_{u,k}\ [\mathrm{kN/m^2}]", 1))

#: Ohne Wert in einer Tabelle.
_LEER = "–"


def annahmen(wand: Wand) -> List[str]:
    """Was das Werkzeug für diese Wand annimmt, je als Satz."""
    saetze = [ANNAHME_SCHNITT, ANNAHME_VORZEICHEN,
              ANNAHME_WIDERSTAND if wand.art is Erddruckart.PASSIV else ANNAHME_EINWIRKUNG]
    if len(wand.schichten) > 1 and abs(wand.beta) > 1e-12:
        saetze.append(T("Die Grenzen der Schichten liegen auch unter geneigtem Gelände waagrecht; "
                        "jede Schicht rechnet mit ihrem Beiwert und der Last der Schichten darüber "
                        "({kap}) – nach Vorgabe, nicht nachgeschlagen: das Buch zeigt Schichten "
                        "nur unter waagrechtem Gelände.", kap=regeln.KAP_SCHICHTEN))
    return saetze


def schreiben(p: Protokoll, befund: Befund, basis: str, *, im_bauteil: bool = False) -> None:
    """
    Die ganze Herleitung -- nichts davon geht in den Befund ein, also still
    gar keine. ``basis``: die Kennung der Wand, unter der die Zwischenwerte
    der Bemessung stehen. ``im_bauteil``: wo der Erddruck ein Schritt in der
    Rechnung eines Bauteils ist, einer Stützmauer etwa -- ohne die
    Gleitfläche, die nur fürs Bild da ist, ohne die Bemessungswerte des
    Erddrucks, der dort mit eigenen Beiwerten zählt, und ohne Annahmen und
    was zu bedenken bleibt: das sagt das Bauteil selbst, einmal für alle.
    """
    if p.still:
        return
    wand = befund.wand
    p.titel(T("Wand und Boden"), ebene=3)
    for satz in () if im_bauteil else annahmen(wand):
        p.annahme(satz)
    p.tabelle(*_wandtabelle(wand), titel=T("Wand"))
    p.text(_art_satz(wand))
    if wand.schichten:
        p.tabelle(*_schichttabelle(wand), titel=T("Schichten"))
    for meldung in befund.meldungen:
        (p.warnung if meldung.haelt_an else p.hinweis)(meldung.text)
    if not befund.gerechnet:
        return
    _beiwerte(p, befund)
    if not im_bauteil and befund.wand.art is not Erddruckart.RUHE:
        _gleitflaeche(p, befund)
    _verlauf(p, befund)
    _resultierende(p, befund)
    if not im_bauteil or wand.art is Erddruckart.PASSIV:
        _bemessung(p, befund, Zwischenwerte(basis))
    if not im_bauteil:
        _hinweise(p, befund)


# ===========================================================================
# Wand und Boden
# ===========================================================================


def _zahl(wert: float, stellen: int = 2) -> Mathe:
    return Mathe(fest(wert, stellen))


def _wandtabelle(wand: Wand) -> Tuple[List[Zelle], List[List[Zelle]]]:
    """Höhe, Neigungen, Auflasten und Grundwasser der Wand, in einer Zeile."""
    kopf: List[Zelle] = [Mathe(r"H\ [\mathrm{m}]"), Mathe(r"\alpha\ [^\circ]"),
                         Mathe(r"\beta\ [^\circ]"), Mathe(r"q_G\ [\mathrm{kN/m^2}]"),
                         Mathe(r"q_Q\ [\mathrm{kN/m^2}]"), Mathe(r"t_w\ [\mathrm{m}]"),
                         Mathe(r"\gamma_w\ [\mathrm{kN/m^3}]")]
    t_w = wand.grundwasser
    zeile: List[Zelle] = [_zahl(wand.hoehe), _zahl(wand.alpha, 1), _zahl(wand.beta, 1),
                          _zahl(wand.q_staendig, 1), _zahl(wand.q_veraenderlich, 1),
                          _zahl(t_w) if t_w is not None else T("kein Grundwasser"),
                          _zahl(wand.gamma_w, 1) if t_w is not None else _LEER]
    return kopf, [zeile]


def _art_satz(wand: Wand) -> str:
    """Welcher Erddruck gerechnet wird und an welcher Wand -- je Stellung ein ganzer Satz."""
    art = {Erddruckart.AKTIV: T("Gerechnet wird der aktive Erddruck."),
           Erddruckart.ERHOEHT: T("Gerechnet wird der erhöhte aktive Erddruck, mit μ = {mu:g} "
                                  "zwischen aktivem Erddruck und Ruhedruck.", mu=wand.mu),
           Erddruckart.RUHE: T("Gerechnet wird der Ruhedruck."),
           Erddruckart.PASSIV: T("Gerechnet wird der Erdwiderstand.")}[wand.art]
    if wand.im_boden:
        return verbunden((art, T("Die «Wand» ist eine gedachte Ebene im Boden: dort reibt Boden "
                                 "auf Boden, und der Erddruck wirkt parallel zum Gelände, δ = β "
                                 "({kap}).", kap=normstelle("Kap. 9.3.17"))))
    reibung = {Wandreibung.RAU: T("Die Wand ist rau: δ = 2/3 · φ'_k beim aktiven Erddruck, δ = β "
                                  "beim Ruhedruck, δ = −φ'_k / 2 beim Erdwiderstand ({stelle}).",
                                  stelle=regeln.SIA_WANDREIBUNG),
               Wandreibung.GLATT: T("Die Wand ist glatt: δ = 0 ({stelle}).",
                                    stelle=regeln.SIA_WANDREIBUNG)}[wand.wandreibung]
    return verbunden((art, reibung))


def _schichttabelle(wand: Wand) -> Tuple[List[Zelle], List[List[Zelle]]]:
    """Je Schicht Lage und Boden; was ihr Verhalten nicht liest, bleibt leer."""
    kopf: List[Zelle] = [T("Schicht"), T("Verhalten"), Mathe(r"z_o\ [\mathrm{m}]"),
                         Mathe(r"z_u\ [\mathrm{m}]")] + [Mathe(k) for k, _ in _SPALTEN]
    zeilen: List[List[Zelle]] = []
    for schicht, (oben, unten) in zip(wand.schichten, wand.grenzen):
        gelesen = {"gamma", "gamma_g", *schicht.verhalten.festigkeiten}
        werte = [_zahl(getattr(schicht, feld), stellen) if feld in gelesen else _LEER
                 for feld, (_, stellen) in zip(("gamma", "gamma_g", "phi_k", "c_k", "s_u"),
                                               _SPALTEN)]
        zeilen.append([schicht.name, schicht.verhalten.beschriftung, _zahl(oben),
                       _zahl(unten), *werte])
    return kopf, zeilen


# ===========================================================================
# Beiwerte
# ===========================================================================

#: K_a nach Coulomb, Kap. 9.3.13.
LATEX_AKTIV = (r"K_a = \frac{\cos^2(\varphi' + \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) "
               r"\cdot \left[1 + \sqrt{\dfrac{\sin(\varphi' + \delta) \cdot \sin(\varphi' - \beta)}"
               r"{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}")
#: K_p nach Coulomb, Kap. 9.3.13.
LATEX_PASSIV = (r"K_p = \frac{\cos^2(\varphi' - \alpha)}{\cos^2\alpha \cdot \cos(\delta - \alpha) "
                r"\cdot \left[1 - \sqrt{\dfrac{\sin(\varphi' - \delta) \cdot \sin(\varphi' + \beta)}"
                r"{\cos(\delta - \alpha) \cdot \cos(\alpha + \beta)}}\right]^2}")
#: K_0, SIA 261:2020, Gl. (5).
LATEX_RUHE = r"K_0 = \frac{(1 - \sin\varphi'_k) \cdot (1 + \sin\beta)}{\cos\beta}"


def _beiwerte(p: Protokoll, befund: Befund) -> None:
    """Die Formeln der Beiwerte, je Art eine Tabelle über die Schichten, dazu die Auflast und Caquot-Kérisel."""
    wand, werte = befund.wand, befund.schichten
    p.titel(T("Beiwerte"), ebene=3)
    if wand.art.mit_aktivem:
        p.ansatz(LATEX_AKTIV, titel=T("Aktiver Erddruck nach Coulomb"),
                 referenz=regeln.KAP_COULOMB, name="Beiwert des aktiven Erddrucks nach Coulomb")
    if wand.art.mit_ruhedruck:
        p.ansatz(LATEX_RUHE, titel=T("Ruhedruckbeiwert für normal konsolidierten Boden"),
                 referenz=regeln.SIA_RUHE, name="Ruhedruckbeiwert")
    if wand.art is Erddruckart.PASSIV:
        p.ansatz(LATEX_PASSIV, titel=T("Erdwiderstand nach Coulomb"),
                 referenz=regeln.KAP_COULOMB, name="Beiwert des Erdwiderstands nach Coulomb")
    p.ansatz(r"K_h = K \cdot \cos(\delta - \alpha), \quad K_v = K \cdot \sin(\delta - \alpha)",
             titel=T("Waagrecht und lotrecht"), referenz=regeln.KAP_COULOMB,
             name="Erddruckbeiwert waagrecht und lotrecht")
    if any(sw.schicht.undrainiert for sw in werte):
        p.text(T("Eine undrainierte Schicht rechnet ohne Reibung, φ = 0, mit c = s_u,k und totalen "
                 "Spannungen ({kap}): K_h = 1 und K_v = −tan α.", kap=regeln.KAP_UNDRAINIERT))
    for titel, beiwert in ((T("Aktiver Erddruck"), lambda sw: sw.aktiv),
                           (T("Ruhedruck"), lambda sw: sw.ruhe),
                           (T("Erdwiderstand"), lambda sw: sw.passiv)):
        if beiwert(werte[0]) is not None:
            p.tabelle(*_beiwerttabelle(werte, beiwert), titel=titel)
    f = werte[0].auflastfaktor
    if abs(f - 1.0) > 1e-9 and wand.art is not Erddruckart.RUHE:
        p.ansatz(r"f_q = \frac{1}{1 - \tan\alpha \cdot \tan\beta}",
                 titel=T("Auflast am Keil nach Coulomb"), referenz=regeln.KAP_GLEITKEIL,
                 name="Auflast am Keil nach Coulomb")
        p.text(T("Die Auflast q gilt je Fläche im Grundriss. Am Keil nach Coulomb wächst sie wie "
                 "sein Gewicht mit seiner Breite; aus dem Gleichgewicht des Keils ({kap}) drückt "
                 "sie darum mit f_q · K · q, f_q = {f:.3f} – nach Vorgabe, nicht nachgeschlagen.",
                 f=f, kap=regeln.KAP_GLEITKEIL))
    if (wand.art is Erddruckart.PASSIV and wand.wandreibung is Wandreibung.RAU
            and abs(wand.alpha) < 1e-12 and abs(wand.beta) < 1e-12):
        _caquot_kerisel(p, werte)


def _beiwerttabelle(werte: Sequence[Schichtwerte], beiwert) -> Tuple[List[Zelle], List[List[Zelle]]]:
    """Je Schicht δ, K, K_h und K_v eines Beiwerts."""
    kopf: List[Zelle] = [T("Schicht"), Mathe(r"\varphi\ [^\circ]"), Mathe(r"\delta\ [^\circ]"),
                         Mathe("K"), Mathe("K_h"), Mathe("K_v")]
    zeilen: List[List[Zelle]] = []
    for sw in werte:
        k: Beiwert = beiwert(sw)
        zeilen.append([sw.schicht.name, _zahl(math.degrees(sw.schicht.phi), 1),
                       _zahl(math.degrees(k.delta), 1), _zahl(k.K, 3), _zahl(k.h, 3),
                       _zahl(k.v, 3)])
    return kopf, zeilen


def _caquot_kerisel(p: Protokoll, werte: Sequence[Schichtwerte]) -> None:
    """K_ph nach Coulomb neben dem aus Tabelle 10.6 nach Caquot-Kérisel, je Schicht."""
    zeilen: List[List[Zelle]] = []
    for sw in werte:
        phi = sw.schicht.phi_k
        tabelle = (None if sw.schicht.undrainiert
                   else regeln.caquot_kerisel(phi, abs(sw.passiv.delta) / sw.schicht.phi))
        zeilen.append([sw.schicht.name, _zahl(math.degrees(sw.schicht.phi), 1),
                       _zahl(sw.passiv.h, 2),
                       _zahl(tabelle, 2) if tabelle is not None else _LEER,
                       _zahl(100.0 * (sw.passiv.h / tabelle - 1.0), 1) if tabelle else _LEER])
    p.tabelle([T("Schicht"), Mathe(r"\varphi\ [^\circ]"), Mathe(r"K_{ph}"), Mathe(r"K_{ph,CK}"),
               Mathe(r"K_{ph} / K_{ph,CK} - 1\ [\%]")], zeilen,
              titel=T("Vergleich mit gekrümmter Gleitfläche"))
    p.text(T("K_ph,CK ist der Erdwiderstand nach Caquot-Kérisel mit gekrümmter Gleitfläche ({kap}, "
             "abgelesen, für φ' von 15° bis 45°). Mit ebener Gleitfläche gibt Coulomb mehr; bis "
             "|δ| ≤ φ'/2 bleibt der Unterschied klein, und es gilt Coulomb ({kap_eben}).",
             kap=regeln.KAP_TABELLE, kap_eben=regeln.KAP_EBENE_GLEITFLAECHE))


# ===========================================================================
# Gleitfläche
# ===========================================================================


def _gleitflaeche(p: Protokoll, befund: Befund) -> None:
    """Der Keil nach Kap. 14.5, je Schicht ϑ, und die Ecken des ganzen Keils."""
    wand = befund.wand
    aktiv = wand.art.mit_aktivem
    p.titel(T("Gleitfläche"), ebene=3)
    p.ansatz(r"d = H \cdot \frac{1 - \tan\vartheta \cdot \tan\alpha}{\tan\vartheta - \tan\beta}, "
             r"\quad G = \tfrac{1}{2} \cdot \gamma \cdot H \cdot d \cdot (1 - \tan\alpha \cdot "
             r"\tan\beta), \quad l = \frac{H \cdot \tan\alpha + d}{\cos\vartheta}",
             titel=T("Keil mit ebener Gleitfläche"), referenz=regeln.KAP_GLEITKEIL,
             name="Keil mit ebener Gleitfläche")
    if aktiv:
        p.ansatz(r"E_a(\vartheta) = \frac{G \cdot \sin(\vartheta - \varphi') - c' \cdot l \cdot "
                 r"\cos\varphi'}{\cos(\vartheta - \varphi' - \delta + \alpha)} \rightarrow \max",
                 titel=T("Aktiver Erddruck des Keils"), referenz=regeln.KAP_GLEITKEIL,
                 name="Aktiver Erddruck des Keils")
    else:
        p.ansatz(r"E_p(\vartheta) = \frac{G \cdot \sin(\vartheta + \varphi') + c' \cdot l \cdot "
                 r"\cos\varphi'}{\cos(\vartheta + \varphi' - \delta + \alpha)} \rightarrow \min",
                 titel=T("Erdwiderstand des Keils"), referenz=regeln.KAP_GLEITKEIL,
                 name="Erdwiderstand des Keils")
    p.hinweis(T("Im Buch steht im Nenner von l cos α statt cos ϑ ({kap}) – ein Druckfehler: für "
                "α = β = 0 gäbe das H / tan ϑ, die Gleitfläche ist aber H / sin ϑ lang. Hier "
                "steht cos ϑ.", kap=regeln.KAP_GLEITKEIL))
    p.text(T("Je Schicht die Neigung ϑ, unter der ihr Keil ohne Kohäsion den grössten aktiven "
             "Erddruck gibt – derselbe Keil, aus dem ihr K kommt; die Kohäsion zählt danach für "
             "sich.") if aktiv else
           T("Je Schicht die Neigung ϑ, unter der ihr Keil ohne Kohäsion den kleinsten "
             "Erdwiderstand gibt – derselbe Keil, aus dem ihr K kommt; die Kohäsion zählt danach "
             "für sich."))
    if any(sw.schicht.undrainiert for sw in befund.schichten):
        p.text(T("In einer undrainierten Schicht hängt ohne Reibung nur der Anteil der Kohäsion "
                 "an ϑ: ϑ ist dort die Neigung, unter der sie am wenigsten trägt."))
    p.tabelle([T("Schicht"), Mathe(r"\vartheta\ [^\circ]")],
              [[sw.schicht.name,
                _zahl(sw.gleitwinkel, 2) if sw.gleitwinkel is not None else _LEER]
               for sw in befund.schichten], titel=T("Neigung der Gleitfläche"))
    keil = befund.gleitkeil
    if keil is None:
        p.hinweis(T("Die Gleitfläche liefe parallel zum Gelände – der Keil endet nicht und wird "
                    "nicht gezeichnet."))
        return
    if len(befund.schichten) > 1:
        p.text(T("Vom Fuss der Wand an läuft die Gleitfläche in jeder Schicht unter deren ϑ bis "
                 "zur nächsten Grenze, in der obersten bis zum Gelände."))
    p.text(T("Ecken des Gleitkeils, x waagrecht ab dem Kopf der Wand in den Boden, z ab dem Kopf "
             "nach unten, in m: {ecken}.", ecken=_punkte(keil.ecken)))
    if keil.gestrichelt:
        p.text(T("Beim erhöhten aktiven Erddruck gleitet der Boden nicht: der Keil zeigt nur, wo "
                 "der aktive Erddruck ihn gleiten liesse."))


def _punkte(punkte: Sequence[Punkt]) -> str:
    """Die Ecken als «(0.00; 0.00), (−0.42; 4.00) und (2.31; 0.00)» -- mit echtem Minus."""
    return aufgezaehlt([f"({_ort(x)}; {_ort(z)})" for x, z in punkte])


def _ort(wert: float) -> str:
    return fest(wert, 2).replace("-", "−")


# ===========================================================================
# Verlauf
# ===========================================================================


def _verlauf(p: Protokoll, befund: Befund) -> None:
    """Die Formeln des Verlaufs, die Zugzone und die Tabelle über die Tiefe."""
    wand = befund.wand
    p.titel(T("Verlauf über die Tiefe"), ebene=3)
    p.ansatz(r"\sigma_v = \sum \gamma_i \cdot \Delta z_i, \quad u = \gamma_w \cdot (z - t_w), "
             r"\quad \sigma'_v = \sigma_v - u", titel=T("Spannungen im Boden"),
             referenz=regeln.KAP_SCHICHTEN, name="Spannungen im Boden hinter der Wand")
    if wand.art.mit_aktivem:
        p.ansatz(r"e_{ah} = K_{ah} \cdot (\sigma'_v + f_q \cdot q) - 2 \cdot c'_k \cdot "
                 r"\sqrt{K_{ah}}, \quad e_{av} = e_{ah} \cdot \tan(\delta - \alpha)",
                 titel=T("Aktiver Erddruck"), referenz=regeln.SIA_AKTIV,
                 name="Aktiver Erddruck über die Tiefe")
    if wand.art.mit_ruhedruck:
        p.ansatz(r"e_{0h} = K_{0h} \cdot (\sigma'_v + q), \quad e_{0v} = e_{0h} \cdot "
                 r"\tan(\delta - \alpha)", titel=T("Ruhedruck"), referenz=regeln.SIA_RUHE,
                 name="Ruhedruck über die Tiefe")
    if wand.art is Erddruckart.ERHOEHT:
        p.ansatz(r"e = e_a + \mu \cdot (e_0 - e_a)", titel=T("Erhöht aktiv, je Komponente"),
                 referenz=normstelle("nach Vorgabe, nicht nachgeschlagen"),
                 name="Erhöhter aktiver Erddruck über die Tiefe")
        p.annahme(T("Der Anteil μ ist nach Vorgabe, nicht nachgeschlagen; vorgegeben ist μ = 0.5, "
                    "das Mittel aus aktivem Erddruck und Ruhedruck."))
    if wand.art is Erddruckart.PASSIV:
        p.ansatz(r"e_{ph} = K_{ph} \cdot (\sigma'_v + f_q \cdot q) + 2 \cdot c'_k \cdot "
                 r"\sqrt{K_{ph}}, \quad e_{pv} = e_{ph} \cdot \tan(\delta - \alpha)",
                 titel=T("Erdwiderstand"), referenz=regeln.SIA_PASSIV,
                 name="Erdwiderstand über die Tiefe")
    if wand.art.mit_ruhedruck:
        p.text(T("Der Ruhedruck rechnet ohne Kohäsion."))
        if abs(wand.alpha) > 1e-12:
            p.text(T("An der geneigten Wand gilt K_0 wie an einer lotrechten, unter δ zur Normalen "
                     "der Wand – nach Vorgabe, nicht nachgeschlagen."))
    if any(sw.schicht.undrainiert for sw in befund.schichten):
        p.text(T("Undrainiert steht statt σ'_v die totale Spannung σ_v, statt c'_k die "
                 "Scherfestigkeit s_u,k, und das Wasser steckt in σ_v: es drückt dort nicht für "
                 "sich ({kap}).", kap=regeln.KAP_UNDRAINIERT))
    zugzone = wand.art.mit_aktivem and any(sw.schicht.c > 0.0 for sw in befund.schichten)
    if zugzone:
        p.text(_zugzone_satz(wand))
    if wand.q_veraenderlich > 0.0:
        p.text(T("Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der "
                 "ohne sie.") if not zugzone else
               T("Was die veränderliche Auflast beiträgt, ist der Erddruck mit ihr weniger der "
                 "ohne sie; wo sie die Zugzone verschiebt, kann das stellenweise negativ sein."))
    p.tabelle(*_verlaufstabelle(befund), titel=T("Verlauf, charakteristisch"))


def _zugzone_satz(wand: Wand) -> str:
    """Was in der Zugzone gilt -- je Stellung ein ganzer Satz."""
    satz = {Zugzone.MINDESTDRUCK: T(
                "Wo der aktive Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 kN/m² ({stelle}). "
                "Bis wohin, ist nach Vorgabe, nicht nachgeschlagen: bis der Rechenwert 5 kN/m² "
                "erreicht – so springt der Verlauf nicht.", stelle=regeln.SIA_ZUGZONE),
            Zugzone.OHNE_KOHAESION: T(
                "Bis in die Tiefe, in der der aktive Erddruck mit Kohäsion null wird, gilt er "
                "ohne Kohäsion ({stelle}); dort springt er auf null und wächst mit dem "
                "Rechenwert weiter.", stelle=regeln.SIA_ZUGZONE)}[wand.zugzone]
    if any(s.undrainiert for s in wand.schichten):
        return verbunden((satz, T("In einer undrainierten Schicht gilt dasselbe mit s_u,k – nach "
                                  "Vorgabe, nicht nachgeschlagen.")))
    return satz


def _verlaufstabelle(befund: Befund) -> Tuple[List[Zelle], List[List[Zelle]]]:
    """
    Je Strecke eine Zeile an ihrer Ober- und eine an ihrer Unterkante -- die
    obere nur, wo sich an der Grenze etwas ändert. e_h und e_v mit der
    veränderlichen Auflast, charakteristisch.
    """
    kopf: List[Zelle] = [Mathe(r"z\ [\mathrm{m}]"), T("Schicht"),
                         Mathe(r"\sigma_v\ [\mathrm{kN/m^2}]"), Mathe(r"u\ [\mathrm{kN/m^2}]"),
                         Mathe(r"e_h\ [\mathrm{kN/m^2}]"), Mathe(r"e_v\ [\mathrm{kN/m^2}]"),
                         Mathe(r"w\ [\mathrm{kN/m^2}]")]
    zeilen: List[List[Zelle]] = []
    vorher: Optional[Tuple[float, ...]] = None
    for s in befund.strecken:
        name = befund.wand.schichten[s.schicht].name
        for k, z in ((0, s.oben), (1, s.unten)):
            werte = (s.sigma_v[k], s.u[k], s.e_h[k] + s.e_h_q[k], s.e_v[k] + s.e_v_q[k], s.w[k])
            if k == 0 and vorher is not None and all(
                    abs(a - b) < 5e-4 for a, b in zip(vorher, (z, *werte))):
                continue
            zeilen.append([_zahl(z), name, *[_zahl(w, 2) for w in werte]])
            vorher = (z, *werte)
    return kopf, zeilen


# ===========================================================================
# Resultierende und Bemessung
# ===========================================================================


def _ursachen(k: Kraefte, zusammen: bool) -> List[Tuple[str, Optional[Resultierende]]]:
    ursachen = [(T("Boden mit ständiger Auflast"), k.boden),
                (T("Veränderliche Auflast"), k.auflast), (T("Wasser"), k.wasser)]
    return ursachen + [(T("Zusammen"), k.gesamt)] if zusammen else ursachen


def _krafttabelle(k: Kraefte, zusammen: bool = True) -> Tuple[List[Zelle], List[List[Zelle]]]:
    """
    Je Ursache die waagrechte und die lotrechte Kraft und die Tiefe, in der
    sie angreifen -- ``zusammen`` mit ihrer Summe.
    """
    kopf: List[Zelle] = [T("Ursache"), Mathe(r"E_h\ [\mathrm{kN/m}]"),
                         Mathe(r"E_v\ [\mathrm{kN/m}]"), Mathe(r"z_h\ [\mathrm{m}]"),
                         Mathe(r"z_v\ [\mathrm{m}]")]
    zeilen: List[List[Zelle]] = []
    for name, r in _ursachen(k, zusammen):
        if r is None:
            zeilen.append([name, T("zählt nicht"), _LEER, _LEER, _LEER])
            continue
        zeilen.append([name, _zahl(r.h, 1), _zahl(r.v, 1),
                       _zahl(r.z_h) if r.z_h is not None else _LEER,
                       _zahl(r.z_v) if r.z_v is not None else _LEER])
    return kopf, zeilen


def _resultierende(p: Protokoll, befund: Befund) -> None:
    """Die Resultierenden je Ursache, charakteristisch."""
    p.titel(T("Resultierende"), ebene=3)
    p.ansatz(r"E_h = \int_0^H e_h \,\mathrm{d}z, \quad z_h = \frac{1}{E_h} \int_0^H e_h \cdot z "
             r"\,\mathrm{d}z", titel=T("Kraft und Angriffspunkt je Meter Wand"),
             name="Resultierende des Erddrucks und ihr Angriffspunkt")
    if abs(befund.wand.alpha) > 1e-12 and befund.charakteristisch.wasser.h > 0.0:
        p.text(T("Das Wasser drückt normal zur Wand: lotrecht −tan α mal so viel wie "
                 "waagrecht."))
    p.tabelle(*_krafttabelle(befund.charakteristisch), titel=T("Charakteristisch"))


def _bemessung(p: Protokoll, befund: Befund, werte: Zwischenwerte) -> None:
    """Die Bemessungswerte: Erddruck mit γ_G,Q, Wasser mit γ_W, der Erdwiderstand durch γ_M."""
    wand, k, d = befund.wand, befund.charakteristisch, befund.bemessung
    p.titel(T("Bemessungswerte"), ebene=3)
    p.annahme(T("Jede Kraft mit allen ihren Komponenten mit demselben Beiwert ({stelle}).",
                stelle=SIA_KOMPONENTEN))

    def kraft(name: str, symbol: str, wert: float) -> Wert:
        return werte.wert(name, symbol, Groesse(wert, KN_PRO_M), stellen=1)

    if wand.art is Erddruckart.PASSIV:
        gamma_m = werte.zahl("gamma_M", r"\gamma_M", wand.gamma_m, stellen=2)
        for richtung, k_wert, d_wert in (("h", k.boden.h, d.boden.h), ("v", k.boden.v, d.boden.v)):
            p.formel(kraft(f"R_{richtung}d", rf"R_{{{richtung},d}}", d_wert),
                     r"\frac{@E}{@gamma}",
                     # Der Boden mit der ständigen Auflast, wie E_G beim aktiven: E_ph,k
                     # allein hiesse in der Zeichnung der Erdwiderstand mit der
                     # veränderlichen Auflast (bis 2026-12-18 hiessen beide so).
                     {"E": kraft(f"E_p{richtung}Gk", rf"E_{{p{richtung},G,k}}", k_wert),
                      "gamma": gamma_m},
                     titel=T("Erdwiderstand waagrecht") if richtung == "h" else
                     T("Erdwiderstand lotrecht"),
                     referenz=regeln.SIA_WIDERSTAND, name="Bemessungswert des Erdwiderstands")
        p.text(T("Die veränderliche Auflast zählt im Erdwiderstand nicht: sie wirkt günstig und "
                 "liegt nicht immer – nach Vorgabe, nicht nachgeschlagen."))
    else:
        gamma = werte.zahl("gamma_GQ", r"\gamma_{G,Q}", wand.gamma_erddruck, stellen=2)
        for richtung, boden, auflast, d_wert in (
                ("h", k.boden.h, k.auflast.h, d.erddruck.h),
                ("v", k.boden.v, k.auflast.v, d.erddruck.v)):
            p.formel(kraft(f"E_{richtung}d", rf"E_{{{richtung},d}}", d_wert),
                     r"@gamma \cdot (@E_G + @E_Q)",
                     {"gamma": gamma,
                      "E_G": kraft(f"E_{richtung}Gk", rf"E_{{{richtung},G,k}}", boden),
                      "E_Q": kraft(f"E_{richtung}Qk", rf"E_{{{richtung},Q,k}}", auflast)},
                     titel=T("Erddruck waagrecht") if richtung == "h" else
                     T("Erddruck lotrecht"),
                     referenz=SIA_LASTBEIWERTE, name="Bemessungswert des Erddrucks")
    if k.wasser.h > 0.0:
        gamma_w = werte.zahl("gamma_W", r"\gamma_W", wand.gamma_wasser, stellen=2)
        p.formel(kraft("W_hd", r"W_{h,d}", d.wasser.h), r"@gamma \cdot @W",
                 {"gamma": gamma_w, "W": kraft("W_hk", r"W_{h,k}", k.wasser.h)},
                 titel=T("Wasserdruck waagrecht"), referenz=SIA_LASTBEIWERTE,
                 name="Bemessungswert des Grundwasserdrucks")
        if wand.art is Erddruckart.PASSIV:
            p.hinweis(T("Der Wasserdruck ist eine Einwirkung für sich; auf beiden Seiten einer Wand "
                        "darf er denselben Lastbeiwert tragen ({stelle}).",
                        stelle=normstelle("SIA 267:2013, 12.5.2.1, Gl. (80), (81)")))
    # Ein Widerstand und eine Einwirkung zusammen gäben keinen Bemessungswert.
    p.tabelle(*_krafttabelle(d, zusammen=wand.art is not Erddruckart.PASSIV),
              titel=T("Bemessungswerte"))


# ===========================================================================
# Was die Rechnung nicht enthält
# ===========================================================================


def _hinweise(p: Protokoll, befund: Befund) -> None:
    """Was zu bedenken bleibt -- je Art."""
    wand = befund.wand
    p.titel(T("Nicht gerechnet"), ebene=3)
    p.hinweis(T("Wird hinter der Wand verdichtet, ist auch der Verdichtungsdruck zu bedenken; "
                "stark verdichtet kann er über dem Ruhedruck liegen ({stelle}).",
                stelle=normstelle("SIA 261:2020, 4.3.1.6; SIA 267:2013, 12.4.3.6")))
    p.hinweis(T("Der Verlauf ist nicht umgelagert; wie die Stützung der Wand ihn umlagert, sagt "
                "{stelle}.", stelle=normstelle("SIA 261:2020, 4.3.3.1, Tabelle 2")))
    if wand.art is not Erddruckart.PASSIV:
        p.hinweis(T("Steckt die Wand unten im Boden, gilt der Lastbeiwert nur über der Aushubkote; "
                    "darunter zählt der aktive Erddruck charakteristisch ({stelle}).",
                    stelle=normstelle("SIA 267:2013, 12.5.2.1, Gl. (77), (78), Figur 9")))
        return
    p.hinweis(T("Der Erdwiderstand setzt eine Verschiebung der Wand gegen den Boden voraus, die "
                "zum Tragwerk passen muss; passt sie nicht, zählt weniger, oder der Boden wird als "
                "Teil des Tragwerks gerechnet ({stelle}).",
                stelle=normstelle("SIA 261:2020, 4.3.1.5")))
    if wand.wandreibung is Wandreibung.RAU:
        p.hinweis(T("Mit δ < 0 schiebt der Erdwiderstand die Wand nach oben: die lotrechten Kräfte "
                    "an der Wand, ihr Gewicht mitgezählt, müssen nach unten zeigen, sonst ist die "
                    "Wandreibung überschätzt ({stelle}).",
                    stelle=normstelle("Kap. 10.3; SIA 267:2013, 12.4.2.2")))
    p.hinweis(T("Hängt die Standfestigkeit am Erdwiderstand, liegt die Sohle vor der Wand um Δa "
                "tiefer: frei stehend 10 % der Wandhöhe, gestützt 10 % der Höhe zwischen der "
                "untersten Stütze und der Sohle, je höchstens 0.50 m ({stelle}).",
                stelle=normstelle("SIA 267:2013, 12.4.2.1")))
