"""
opencivil/mauerwerk/uebersicht.py -- was die Zusammenfassung einer Wand über ihren Nachweisen zeigt.

VERANTWORTUNG:
Die Angaben zur Wand -- ihr Mauerwerk, wie es gemauert ist, ihre Dicke
(:func:`angaben`) -- und die Tabelle ihrer Werte: je Wert der des
Mauerwerks und der, mit dem die Wand rechnet, im Verband mit seinem Faktor
(:func:`wertetabelle`). Unter den Nachweisen ihre Produkte, eine
Stückliste mit den Sätzen darunter (:func:`produkttabelle`). Alles aus dem
Befund der Wand (:class:`~opencivil.mauerwerk.werk.Wandbefund`). Bis
2026-11-28 stellte die Oberfläche die Tabelle der Bemessungswerte selbst
zusammen; seit die Wand Nachweise führt, steht sie wie bei jedem Bauteil
über deren Tabelle, auch im Bericht.
"""

from __future__ import annotations

from typing import List, Optional, Tuple

from opencivil.core.einheiten import EINHEITSLOS
from opencivil.core.latex import Mathe, als_text, formeltext
from opencivil.core.protokoll import GleichungBlock, TabellenBlock
from opencivil.core.sprache import T, verbunden
from opencivil.mauerwerk import produkte
from opencivil.mauerwerk.kennwerte import quelle, tabellenwerte, wertetitel
from opencivil.mauerwerk.modell import Kombinationsart
from opencivil.mauerwerk.werk import Mauerwerkswand, Wandbefund
from opencivil.stabwerk.system import Meldung


def angaben(befund: Wandbefund) -> GleichungBlock:
    """
    Was über der Tabelle steht: Mauerwerk, wie gemauert -- im Verband mit
    seinem Faktor, den μ_d nicht trägt --, Stossfugen und Dicke.
    """
    w = befund.wand
    if befund.werte.faktor != 1:
        text = T("Mauerwerk {befund.mauerwerk}, {w.mauerung.beschriftung} – f, E und G mal "
                 "{faktor:.2f}, Stossfugen {w.stossfugen.beschriftung}",
                 befund=befund, w=w, faktor=befund.werte.faktor)
    else:
        text = T("Mauerwerk {befund.mauerwerk}, {w.mauerung.beschriftung}, Stossfugen "
                 "{w.stossfugen.beschriftung}", befund=befund, w=w)
    return GleichungBlock(latex=formeltext((als_text(text), rf" \qquad t_w = {befund.t * 1e3:.0f}"
                                            r"~\mathrm{mm}")), titel=T("Angaben zur Wand"))


def wertetabelle(wand: Mauerwerkswand, befund: Wandbefund) -> TabellenBlock:
    """
    Die Werte des Mauerwerks und der Wand, mit Beschreibung und Zeichen des
    Mauerwerks -- vollfugig f_yd aus dessen f_yd,v --, dieselben wie in der
    Herleitung: rechnet die Wand im Gebrauch, auch die kennzeichnenden Moduln
    und φ, im Verband die Moduln mal dem Faktor. Bis 2026-12-03 fehlten sie
    hier.
    """
    gebrauch = bool(befund.wand.namen(Kombinationsart.GEBRAUCH))
    zeilen = []
    for kurz, _, stellen in tabellenwerte(gebrauch):
        d = wand.mauerwerk.definition(quelle(kurz, befund.wand.vollfugig))
        zeilen.append([d.beschreibung, Mathe(d.symbol),
                       f"{befund.material[d.kurzname]:.{stellen}f}",
                       f"{getattr(befund.werte, kurz):.{stellen}f}",
                       "–" if d.einheit == EINHEITSLOS else d.einheit.beschriftung])
    return TabellenBlock(kopf=[T("Grösse"), T("Zeichen"), befund.mauerwerk, T("Wand"),
                               T("Einheit")],
                         zeilen=zeilen, titel=wertetitel(gebrauch), ausrichtung="llrrl")


def produkttabelle(befund: Wandbefund) -> Tuple[Optional[TabellenBlock], List[Meldung]]:
    """
    Die Produkte der Wand als Tabelle -- Produkt, wo, Masse, Menge, Gewicht
    und Quelle (:func:`~opencivil.mauerwerk.produkte.stueckliste`) -- und
    darunter, was zu ihnen zu sagen ist, zuletzt die Quellen ausgeschrieben.
    Solange die Wand nicht gezeichnet ist, nichts.
    """
    liste = (produkte.stueckliste(befund.wand, befund.t) if befund.gezeichnet
             else produkte.Stueckliste())
    if not liste.zeilen:
        return None, liste.meldungen
    quellen = Meldung(T("Quellen: {quellen}.", quellen=verbunden(liste.quellen, "; ")),
                      fehler=False)
    return TabellenBlock(
        kopf=[T("Produkt"), T("Wo"), T("Masse"), T("Menge"), T("Gewicht"), T("Quelle")],
        zeilen=[[z.produkt, z.ort, z.masse, z.menge, _kilogramm(z.gewicht), z.quelle]
                for z in liste.zeilen],
        # Produkt, Ort und Quelle brechen um: sonst liefe die Tabelle im Bericht über den Rand.
        titel=T("Produkte"), ausrichtung="LLrrrL"), liste.meldungen + [quellen]


def _kilogramm(gewicht: Optional[float]) -> str:
    """Das Gewicht einer Zeile: ab 10 kg ganz, darunter auf ein Zehntel -- «–» ohne Angabe."""
    if gewicht is None:
        return "–"
    return f"{gewicht:.0f} kg" if gewicht >= 10.0 else f"{gewicht:.1f} kg"
