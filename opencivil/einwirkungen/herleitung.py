"""
opencivil/einwirkungen/herleitung.py -- wie ein Gebäude seine Schneelast aufschreibt.

VERANTWORTUNG:
Die Herleitung zu :func:`~opencivil.einwirkungen.schnee.rechne`, in dieser
Folge: was angenommen ist; Bezugshöhe und Schneelast auf dem Gelände; je
Dachseite der Dachformbeiwert und die Last; die Lastmodelle; das Dreieck am
Höhensprung; der Überhang am Dachrand; die Reduktionsbeiwerte ψ; zuletzt,
was die Rechnung nicht enthält.

EINHEITEN:
Wie im Kern: Längen und Höhen in m, Winkel in Grad, Lasten in kN/m².
"""

from __future__ import annotations

from typing import List, Mapping

from opencivil.core.einheiten import GRAD, KN_PRO_M3, M, Groesse, fest, groesstes
from opencivil.core.latex import Mathe, Zelle
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.wert import Wert
from opencivil.einwirkungen import schnee
from opencivil.einwirkungen.schnee import Dachform, Schneebefund, Schneefang

ANNAHME_LAST = T(
    "Die Schneelast wirkt lotrecht und gilt je m² Grundriss, nicht je m² Dachfläche ({stelle}). "
    "Alle Werte sind charakteristisch, ohne Lastbeiwert.", stelle=normstelle(schnee.SIA_LAST))

ANNAHME_KARTE = T(
    "Der Zuschlag zur Meereshöhe ist in der Karte abgelesen ({stelle}); das Werkzeug kennt sie "
    "nicht und prüft ihn nicht.", stelle=normstelle(schnee.SIA_KARTE))

#: Wie ψ_0, ψ_1 und ψ_2 heissen und wofür sie gelten, in dieser Folge.
PSI_NAMEN = (T("Reduktionsbeiwert, selten"), T("Reduktionsbeiwert, häufig"),
             T("Reduktionsbeiwert, quasi-ständig"))
PSI_WOFUER = (T("Für den Schnee als Begleiteinwirkung und den seltenen Wert"),
              T("Für den häufigen Wert"), T("Für den quasi-ständigen Wert"))


def zeichen(stamm: str, befund: Schneebefund, i: int) -> str:
    """Das Zeichen einer Grösse der Dachseite ``i``: mit der Nummer nur, wo es zwei gibt."""
    zwei = len(befund.seiten) > 1
    return {"q": f"q_{{k,{i + 1}}}" if zwei else "q_k",
            "mu": rf"\mu_{{1,{i + 1}}}" if zwei else r"\mu_1",
            "alpha": rf"\alpha_{i + 1}" if zwei else r"\alpha"}[stamm]


def schreiben(p: Protokoll, befund: Schneebefund, basis: str, lasten: Mapping[str, Wert],
              eingaben: Mapping[str, Wert]) -> None:
    """
    Die ganze Herleitung. ``lasten`` sind die Kennzahlen nach Kurzname,
    ``eingaben`` die Zahlen des Gebäudes, wie das Rechenwerk sie liefert.
    """
    if p.still:
        return
    w = Zwischenwerte(basis)
    p.titel(T("Schnee auf dem Gelände"), ebene=3)
    p.annahme(ANNAHME_LAST)
    p.annahme(ANNAHME_KARTE)
    _gelaende(p, befund, w, lasten, eingaben)
    p.titel(T("Schnee auf dem Dach"), ebene=3)
    _dach(p, befund, w, lasten, eingaben)
    if befund.sprung is not None:
        _sprung(p, befund, lasten, eingaben)
    if befund.ueberhang is not None:
        _ueberhang(p, befund, w, lasten)
    _psi(p, befund, w, lasten)
    p.titel(T("Nicht gerechnet"), ebene=3)
    p.hinweis(T("Nicht dabei sind die Lastbilder aneinandergereihter Satteldächer und gewölbter "
                "Dächer ({stelle}).", stelle=normstelle(f"{schnee.SIA}, Figur 3")))


def _h_0(befund: Schneebefund, w: Zwischenwerte) -> Wert:
    return w.wert("h_0", "h_0", Groesse(befund.ort.h_0, M), 0, T("Bezugshöhe"))


def _gelaende(p: Protokoll, befund: Schneebefund, w: Zwischenwerte, lasten: Mapping[str, Wert],
              eingaben: Mapping[str, Wert]) -> None:
    """h_0 aus Meereshöhe und Zuschlag, daraus s_k."""
    h_0 = _h_0(befund, w)
    zuschlag = w.wert("Delta_h_0", r"\Delta h_0", Groesse(befund.ort.zuschlag.meter, M), 0,
                      T("Zuschlag zur Meereshöhe"))
    p.formel(h_0, "@H + @dh", {"H": eingaben["H_M"], "dh": zuschlag},
             referenz=schnee.SIA_KARTE, name="Bezugshöhe der Schneelast")
    p.formel(lasten["s_k"],
             r"\max\left\{\left[1 + \left(\frac{@h_0}{350}\right)^2\right] \cdot 0.4;\ 0.9\right\}",
             {"h_0": h_0}, referenz=schnee.SIA_GELAENDE, empirisch={"h_0": M},
             name="Schneelast auf dem Gelände")


def _dach(p: Protokoll, befund: Schneebefund, w: Zwischenwerte, lasten: Mapping[str, Wert],
          eingaben: Mapping[str, Wert]) -> None:
    """Je Seite μ_1 und q_k, danach die Lastmodelle."""
    ort, dach = befund.ort, befund.dach
    C_e = w.zahl("C_e", "C_e", ort.windlage.C_e)
    p.wert(C_e, titel=T("Expositionsbeiwert, Lage zum Wind {lage}",
                        lage=ort.windlage.beschriftung), referenz=schnee.SIA_LAGE)
    if dach.form is Dachform.PULT:
        p.text(T("Ein Pultdach zählt wie eine Seite eines Satteldachs ({stelle}).",
                 stelle=normstelle(schnee.SIA_PULT)))
    for i, seite in enumerate(befund.seiten):
        mu = w.zahl(f"mu_{seite.kurz}", zeichen("mu", befund, i), seite.mu)
        titel = T("Dachformbeiwert: {seite}", seite=seite.name)
        if dach.gross:
            p.formel(mu, r"0.8 + 0.2 \cdot \min\left[\frac{\max(@b;\ @d) - 20}{5};\ 1\right]",
                     {"b": eingaben["b"], "d": eingaben["d"]}, titel=titel,
                     referenz=schnee.SIA_GROSS, empirisch={"b": M, "d": M},
                     name="Dachformbeiwert grosser flacher Dächer")
        elif dach.schneefang is Schneefang.MIT and dach.form is not Dachform.FLACH:
            p.wert(mu, titel=T("{titel}, der Schnee wird gehalten", titel=titel),
                   referenz=schnee.SIA_SCHNEEFANG)
        else:
            alpha = w.wert(f"alpha_{seite.kurz}", zeichen("alpha", befund, i),
                           Groesse(seite.alpha, GRAD), 1)
            p.formel(mu, r"0.8 \cdot \min\left[\max\left(\frac{60 - @alpha}{30};\ 0\right);\ 1\right]",
                     {"alpha": alpha}, titel=titel, referenz=schnee.SIA_DACHFORM,
                     empirisch={"alpha": GRAD}, name="Dachformbeiwert nach der Neigung")
        p.formel(lasten[f"q_{seite.kurz}"], r"@mu \cdot @C_e \cdot @C_T \cdot @s_k",
                 {"mu": mu, "C_e": C_e, "C_T": eingaben["C_T"], "s_k": lasten["s_k"]},
                 referenz=schnee.SIA_LAST, name="Schneelast auf dem Dach")
    if dach.gross:
        p.text(T("Das Dach ist fast waagrecht und in beiden Richtungen länger als {grenze:g} m: "
                 "Der Beiwert steigt mit der längeren Seite.",
                 grenze=schnee.GROSS_AB))
    p.tabelle(*_lastmodelle(befund), titel=T("Lastmodelle, q in kN/m²"))


def lastbilder(befund: Schneebefund) -> List[tuple]:
    """Je Lastbild sein Name und die Last je Dachseite, in kN/m² (5.3.1)."""
    gleichmaessig = (T("1, gleichmässig"), tuple(s.q for s in befund.seiten))
    if len(befund.seiten) == 1:
        return [gleichmaessig]
    links, rechts = befund.seiten
    return [gleichmaessig, (T("2, links verweht"), (links.q_halb, rechts.q)),
            (T("2, rechts verweht"), (links.q, rechts.q_halb))]


def _lastmodelle(befund: Schneebefund) -> tuple:
    kopf: List[Zelle] = [T("Lastmodell"), *(s.name for s in befund.seiten)]
    return kopf, [[name, *(Mathe(fest(q, 2)) for q in lasten)]
                  for name, lasten in lastbilder(befund)]


def _sprung(p: Protokoll, befund: Schneebefund, lasten: Mapping[str, Wert],
            eingaben: Mapping[str, Wert]) -> None:
    """Das Dreieck neben dem höheren Bau."""
    sprung = befund.sprung
    p.titel(T("Höhensprung"), ebene=3)
    p.text(T("Links steht ein höherer Bau: An seiner Wand liegt doppelt so viel Schnee, und "
             "der Überschuss nimmt geradlinig bis null ab."))
    p.formel(lasten["l_s"], r"2 \cdot @delta", {"delta": eingaben["delta_h"]},
             referenz=schnee.SIA_SPRUNG, name="Länge des Dreiecks am Höhensprung")
    p.formel(lasten["q_max"], "2 \\cdot @q", {"q": lasten[f"q_{befund.seiten[0].kurz}"]},
             referenz=schnee.SIA_SPRUNG, name="Schneelast am Höhensprung")
    if sprung.q_rand > 0.0:
        p.hinweis(T("Das Dreieck reicht über das Dach hinaus: Am freien Rand bleiben davon noch "
                    "{rest:.2f} kN/m².", rest=sprung.q_rand))


def _ueberhang(p: Protokoll, befund: Schneebefund, w: Zwischenwerte,
               lasten: Mapping[str, Wert]) -> None:
    """Der Schnee, der über den Rand auskragender Dachteile hängt."""
    seite = groesstes(befund.seiten, lambda s: s.q)
    raumlast = w.wert("gamma_S", r"\gamma_S", Groesse(schnee.RAUMLAST, KN_PRO_M3), 1,
                      T("Raumlast des Schnees"))
    h_S = w.wert("h_S", "h_S", Groesse(befund.ueberhang.h_S, M), 2, T("Schneehöhe auf dem Dach"))
    p.titel(T("Schneeüberhang"), ebene=3)
    p.text(T("Über {grenze:g} m Meereshöhe hängt an auskragenden Dachteilen Schnee über den Rand, "
             "halb so hoch und halb so breit, wie er auf dem Dach hoch liegt.",
             grenze=schnee.UEBERHANG_AB))
    p.formel(h_S, r"\frac{@q}{@gamma}", {"q": lasten[f"q_{seite.kurz}"], "gamma": raumlast},
             referenz=schnee.SIA_UEBERHANG, name="Schneehöhe auf dem Dach")
    p.formel(lasten["Q_U"], r"\left(\frac{@h_S}{2}\right)^2 \cdot @gamma",
             {"h_S": h_S, "gamma": raumlast}, referenz=schnee.SIA_UEBERHANG,
             name="Schneeüberhang am Dachrand")


def _psi(p: Protokoll, befund: Schneebefund, w: Zwischenwerte, lasten: Mapping[str, Wert]) -> None:
    """ψ_0 bis ψ_2, je aus der Bezugshöhe."""
    p.titel(T("Reduktionsbeiwerte"), ebene=3)
    h_0 = _h_0(befund, w)
    for i, hoehe in enumerate(schnee.PSI_HOEHEN):
        p.formel(lasten[f"psi_{i}"],
                 rf"\max\left(1 - \frac{{{hoehe:.0f}}}{{@h_0}};\ 0\right)", {"h_0": h_0},
                 referenz=schnee.SIA_PSI, empirisch={"h_0": M},
                 name="Reduktionsbeiwerte des Schnees")
