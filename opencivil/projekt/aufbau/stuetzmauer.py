"""
opencivil/projekt/aufbau/stuetzmauer.py -- eine Stützmauer wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.stuetzmauer.StuetzmauerEintrag` die
Mauer des Kerns (:mod:`opencivil.stuetzmauer`) mit Kippen, Kern und je
nach Bauart den Nachweisen im Stahlbeton oder im unbewehrten Beton
(:func:`bauen`) und die Einträge, die sie bindet: ein Grundbruch mit Gleiten
und eine Setzung, gebaut mit dem Code ihrer Apps, wie beim Fundament
(:mod:`~opencivil.projekt.aufbau.bindung`).

DER BAUGRUND:
Die Schichten zählen ab der Oberkante der Mauer. Grundbruch und Setzung
sehen sie ab dem Gelände vorn, die Sohle t darunter: dort ist die seitliche
Auflast kleiner und die Spannung vor dem Aushub auch -- beides die sichere
Seite. Der Boden unter der Sohle trägt. Mit Grundwasser gilt sein Spiegel
vorn; ohne steht er auf der Höhe der Sohle, die Drainage hält ihn dort.

DIE KRÄFTE AN DER SOHLE:
Der Grundbruch bekommt zwei Kombinationen, das Gewicht ungünstig und
günstig (:data:`~opencivil.stuetzmauer.kraefte.TRAGSICHERHEIT`); sie
beantworten eine Frage, massgebend ist die ungünstigere. Die Setzung nimmt
den Gebrauch mit allen Lasten.
"""

from __future__ import annotations

from dataclasses import replace
from typing import TYPE_CHECKING, List, Sequence, Tuple

from opencivil.core.sprache import T, normstelle, ohne_punkt, verbunden
from opencivil.erddruck.werk import Bodenschicht, Grundwasser
from opencivil.fundament.bauteil import REFERENZ_GAMMA_KIPPEN
from opencivil.fundament.pressung import STARR
from opencivil.geotechnik.fundamentform import Fundamentform
from opencivil.geotechnik.setzung import Steifigkeit
from opencivil.material.basis import Baustoff
from opencivil.projekt.felder import als_groesse
from opencivil.projekt.grundbruch import GrundbruchEintrag, GrundbruchkombinationEintrag
from opencivil.projekt.meldung import ProjektFehler, ort_unter, ort_von
from opencivil.projekt.setzung import SetzungEintrag
from opencivil.projekt.stuetzmauer import ErddruckschichtEintrag, StuetzmauerEintrag
from opencivil.stuetzmauer import baugrund as sohle, beton as stahlbeton, unbewehrt
from opencivil.stuetzmauer.bauteil import REFERENZ_GAMMA_INF, VORGABEN, Stuetzmauer
from opencivil.stuetzmauer.geometrie import TOLERANZ, Bauart, ohne_boden
from opencivil.stuetzmauer.herleitung import hinweise
from opencivil.stuetzmauer.kraefte import TRAGSICHERHEIT, Befund, Sohlfall

from opencivil.projekt.aufbau.bindung import (
    Baugrund, baugrund, binden, grundbruch_bauen, setzung_bauen, wiederbelastung,
)
from opencivil.projekt.aufbau.kern import Aufbau, Bauteil, material_von

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart

#: Wo die Nachweise in der Mauer selbst stehen, je Bauart.
IM_BETON = {Bauart.WINKEL: stahlbeton, Bauart.GEWICHT: unbewehrt}

#: Die Felder ihrer Nachweise, in der Folge der Herleitung.
FELDER = tuple(f"stuetzmauer_{k.FELD}" for modul in (sohle, *IM_BETON.values())
               for k in modul.KLASSEN)


def bauen(art: "Bauteilart", eintrag: StuetzmauerEintrag, aufbau: Aufbau) -> Bauteil:
    """
    Die Mauer des Kerns und ihre Nachweise, dahinter die Einträge, die sie
    bindet. Was sie anhält -- ein Boden ohne seine Festigkeit, ein Gelände
    steiler als er --, sagt der Kern, grau, wo etwas fehlt, sonst rot.
    """
    wo = ort_von(eintrag)
    fehlt = ohne_boden([s.d for s in eintrag.schichten], eintrag.H)
    if fehlt is not None:
        raise ProjektFehler(fehlt, wo=wo)
    beton = material_von(aufbau.baustoffe, eintrag, "beton", wo, T("Beton"))
    stahl = (material_von(aufbau.baustoffe, eintrag, "stahl", wo, T("Betonstahl"))
             if eintrag.bauart is Bauart.WINKEL else None)
    wasser = material_von(aufbau.baustoffe, eintrag, "wasser", wo, T("Wasser"))
    schichten = [(s, material_von(aufbau.baustoffe, s, "boden",
                                  ort_unter(wo, T("Schicht {nummer}", nummer=i)), T("Boden")))
                 for i, s in enumerate(eintrag.schichten, start=1)]
    grund = baugrund(ab_dem_gelaende_vorn(schichten, eintrag.H - eintrag.t), wasser, t=eintrag.t,
                     t1=_spiegel(eintrag), aufbau=aufbau)
    mauer = Stuetzmauer(
        name=eintrag.name, kennung=eintrag.kennung, praefix=f"{art.raum}.{eintrag.kennung}",
        bauart=eintrag.bauart, beton=beton, stahl=stahl, fuge=eintrag.fuge, laengs=eintrag.laengs,
        rissanforderung=eintrag.rissanforderung, wasser=wasser, grundwasser=eintrag.grundwasser,
        schichten=[Bodenschicht(name=s.name, d=als_groesse(s, "d"), verhalten=s.verhalten,
                                boden=boden) for s, boden in schichten],
        unter_der_sohle=grund.boden, verhalten=eintrag.verhalten, druck=eintrag.druck,
        druck_gebrauch=eintrag.druck_gebrauch, erdwiderstand=eintrag.erdwiderstand,
        vorgaben={f.kurz: als_groesse(eintrag, f.kurz) for g in VORGABEN for f in g.fuer(eintrag)})
    mauer.ins_rechenwerk(aufbau.werk)
    teil = Bauteil(eintrag, art, mauer)
    befund: Befund = aufbau.befund_im_aufbau(teil)
    if not befund.bereit:
        halt = [m for m in befund.meldungen if m.haelt_an]
        raise ProjektFehler(ohne_punkt(verbunden([m.text for m in halt])), wo=wo,
                            falsch=any(m.fehler for m in halt))
    teil.hinweise = hinweise(befund)
    for n in (*sohle.nachweise(mauer), *IM_BETON[eintrag.bauart].nachweise(mauer)):
        aufbau.eintragen(teil, f"{art.name}_{n.FELD}", eintrag.kennung, n)
    aufbau.teile[eintrag.kennung] = teil
    _gebundene_bauen(art, eintrag, teil, befund, grund, aufbau)
    return teil


def ab_dem_gelaende_vorn(schichten: Sequence[Tuple[ErddruckschichtEintrag, Baustoff]],
                         tiefe: float) -> List[Tuple[ErddruckschichtEintrag, Baustoff]]:
    """Die Schichten ohne ihre obersten ``tiefe`` m: was unter dem Gelände vorn liegt."""
    heraus = []
    for s, boden in schichten:
        weg = min(s.d, tiefe)
        tiefe -= weg
        if s.d - weg > TOLERANZ:
            heraus.append((replace(s, d=s.d - weg), boden))
    return heraus


def _spiegel(eintrag: StuetzmauerEintrag) -> float:
    """Der Grundwasserspiegel für Grundbruch und Setzung, unter dem Gelände vorn -- siehe Dateikopf."""
    return eintrag.t1 if eintrag.grundwasser is Grundwasser.MIT else eintrag.t


def _gebundene_bauen(art: "Bauteilart", eintrag: StuetzmauerEintrag, teil: Bauteil,
                     befund: Befund, grund: Baugrund, aufbau: Aufbau) -> None:
    """Der Grundbruch und die Setzung, je unter der Kennung, die die Mauer vergeben hat."""
    # Hier und nicht oben: das Paket baut seine Arten aus diesem Modul.
    from opencivil.projekt.aufbau import GRUNDBRUCH, SETZUNG

    if eintrag.grundbruch:
        gb = _grundbruch(eintrag, befund, grund)
        binden(art, eintrag, teil, GRUNDBRUCH, gb, lambda: grundbruch_bauen(
            GRUNDBRUCH, gb, eintrag, grund, aufbau, kippen=teil.im_feld(f"{art.name}_kippen"),
            fragen={k.name: eintrag.name for k in gb.kombinationen},
            saetze=[T("Zwei Kombinationen der Mauer: ihr Gewicht einmal mit γ_G,sup = {sup:.2f} "
                      "und mit den veränderlichen lotrechten Lasten, einmal mit "
                      "γ_G,inf = {inf:.2f} und ohne sie ({stelle}); massgebend ist die "
                      "ungünstigere. Der Erddruck trägt in beiden γ_G,Q. Die Tiefe t zählt ab "
                      "dem Gelände vorn. Wie gross die Kräfte sind, steht in der Herleitung der "
                      "Mauer.", sup=eintrag.gamma_G_sup, inf=eintrag.gamma_G_inf,
                      stelle=normstelle(REFERENZ_GAMMA_INF))],
            kippsatz=T("Das Kippen prüft die Mauer selbst, nach Typ 1 mit γ_G,inf = {kipp:.2f} "
                       "({stelle}); die Tabelle zeigt es mit.", kipp=eintrag.gamma_G_kipp,
                       stelle=normstelle(REFERENZ_GAMMA_KIPPEN)), ohne=""), aufbau)
    if eintrag.setzung:
        sigma = 1e3 * befund.sohlen[Sohlfall.SETZUNG].N / befund.mauer.form.B
        # Ohne Fussplatte ist die Mauer ein Klotz: starr, und K gibt es keines.
        starr = befund.K is None or befund.K >= STARR
        q_W, q_E = wiederbelastung(sigma, grund)
        s = SetzungEintrag(
            kennung=eintrag.setzung, name=eintrag.name, form=Fundamentform.STREIFEN,
            B=befund.mauer.form.B, L=befund.mauer.form.B,
            steifigkeit=Steifigkeit.STARR if starr else Steifigkeit.SCHLAFF,
            q_W=q_W / 1e3, q_E=q_E / 1e3, s_zul=eintrag.s_zul, schichten=grund.ab_der_sohle())
        binden(art, eintrag, teil, SETZUNG, s, lambda: setzung_bauen(
            SETZUNG, s, eintrag, aufbau,
            [T("Aus der Mauer im Gebrauch: die mittlere Pressung in der Sohle, σ = {sigma:.1f} "
               "kN/m². Bis zur wirksamen Spannung, die der Boden dort vor dem Aushub trug, "
               "gerechnet ab dem Gelände vorn, σ'_v = {sigma_v:.1f} kN/m², belastet sie ihn "
               "wieder, q_W = {q_W:.1f} kN/m²; der Rest zum ersten Mal, q_E = {q_E:.1f} kN/m². "
               "Die Hinterfüllung belastet den Baugrund auch; ihre Setzung rechnet die App nicht.",
               sigma=sigma / 1e3, sigma_v=grund.sigma_v / 1e3, q_W=q_W / 1e3, q_E=q_E / 1e3)],
            T("Die Fussplatte ist nicht starr, K < 0.1 (Kap. 11.3): die Setzung rechnet "
              "schlaff, unter der Mitte.")), aufbau)


def _grundbruch(eintrag: StuetzmauerEintrag, befund: Befund, grund: Baugrund) -> GrundbruchEintrag:
    """Der Grundbruch eines Streifens so breit wie die Sohle -- siehe Dateikopf."""
    B = befund.mauer.form.B
    return GrundbruchEintrag(
        kennung=eintrag.grundbruch, name=eintrag.name, boden=grund.boden_kennung,
        verhalten=eintrag.verhalten, form=Fundamentform.STREIFEN, abscheren=eintrag.abscheren,
        gamma_phi=eintrag.gamma_phi, gamma_c=eintrag.gamma_c, gamma_cu=eintrag.gamma_cu,
        wasser=eintrag.wasser, b=B, L=B, t1=_spiegel(eintrag), t=eintrag.t,
        delta_faktor=eintrag.delta_faktor, gamma_R=eintrag.gamma_R,
        kombinationen=[GrundbruchkombinationEintrag(
            name=fall.beschriftung, N_Ed=s.N, T_Ed=abs(s.H), M_b=s.M, M_L=0.0)
            for fall, s in befund.sohlen.items() if fall in TRAGSICHERHEIT])
