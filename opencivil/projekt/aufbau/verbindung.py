"""
opencivil/projekt/aufbau/verbindung.py -- eine Verbindung wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.verbindung.VerbindungEintrag` die
Verbindung des Kerns, je nach ihrer Art
(:attr:`~opencivil.verbindungen.arten.Verbindungsart.klasse`), mit ihren Nachweisen je
Kombination (:func:`bauen`). Passen die Masse nicht zusammen -- ein Blech
höher als der Steg, ein Abstand unter dem kleinsten --, rechnet sie nicht,
rot, mit den Sätzen des Kerns.

Ein Stahlknoten fasst andere Verbindungen des Projekts zusammen: seine Teile und
Kombinationen kommen aus ihnen (:mod:`.stahlknoten`).

Neben den Kombinationen von Hand stehen die aus einem Balkensystem
(:mod:`.von_stabenden`) oder, an einem Stützenfuss, die aus dem Stahlknoten über ihm
(:mod:`.vom_knoten`); ihre Herleitung steht vor den Nachweisen, und jeder
Nachweis zeigt von ihnen die massgebende.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from opencivil.core.sprache import T, ohne_punkt, verbunden
from opencivil.projekt.materialfelder import wirkt
from opencivil.projekt.meldung import ProjektFehler, ort_von
from opencivil.projekt.verbindung import VerbindungEintrag
from opencivil.verbindungen import (
    nachweise as am_blech, nachweise_auflager as am_auflager, nachweise_druck as am_druck,
    nachweise_einspannung as am_anker, nachweise_formteil as am_formteil, nachweise_frei as am_freien,
    nachweise_fuge as am_beton,
    nachweise_fuss as am_fuss, nachweise_holz as am_holz, nachweise_holzfuss as am_holzfuss,
    nachweise_knoten as am_knoten, nachweise_ankerplatte as an_ankerplatte, nachweise_rohr as am_rohr,
    nachweise_ausklinkung as an_ausklinkung, nachweise_koecher as am_koecher, nachweise_stabwerk as am_stabwerk,
    nachweise_einleitung as am_flansch_und_steg, nachweise_knotenblech as am_knotenblech,
    nachweise_stahlknoten as an_der_stuetze,
    nachweise_stoss as am_stoss, nachweise_versatz as am_versatz, nachweise_vollgewinde as am_gewinde,
)
from opencivil.verbindungen.arten import Verbindungsart
from opencivil.verbindungen.bauteil import Verbindungsbefund

from opencivil.projekt.aufbau.kern import Aufbau, Bauteil, material_von, ohne_kombination
from opencivil.projekt.aufbau.stahlknoten import knotenteile
from opencivil.projekt.aufbau.vom_knoten import vom_knoten
from opencivil.projekt.aufbau.von_stabenden import von_stabenden

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart

#: Die Felder der Nachweise aller Arten, in der Folge der Herleitung: zuerst
#: die Verbindungsmittel, dann das Holz, das Rohr, dann der Stahl, der Stoss, der Rahmenknoten, der Stützenfuss,
#: der Träger auf Beton, die Ankerplatte, die Fuge im Beton, die Konsole, das ausgeklinkte Auflager, der Köcher
#: die Stütze an einem Knoten mit mehreren Anschlüssen und der freie Knoten.
FELDER = tuple(f"verbindung_{k.FELD}" for k in (
    am_blech.Abscheren, am_formteil.Formteiltrag, *am_holz.NACHWEISE, *am_druck.NACHWEISE, *am_versatz.NACHWEISE,
    *am_gewinde.NACHWEISE[:3], *am_holzfuss.NACHWEISE, *am_rohr.NACHWEISE,
    *am_blech.NACHWEISE[1:], am_knotenblech.Blechknicken, am_blech.Stirnkraft, *am_stoss.EIGENE, *am_knoten.NACHWEISE,
    am_fuss.Fussdruck, *am_anker.NACHWEISE[:3],
    *am_fuss.NACHWEISE[1:], *am_auflager.NACHWEISE, *an_ankerplatte.EIGENE, *am_beton.NACHWEISE,
    *am_stabwerk.NACHWEISE, *an_ausklinkung.EIGENE, *am_koecher.NACHWEISE, *an_der_stuetze.NACHWEISE,
    *am_flansch_und_steg.NACHWEISE, *am_freien.NACHWEISE))

#: Je Materialfeld des Eintrags die Rolle des Stoffs im Kern und wie ihn die Maske nennt.
STOFFE = {"stahl_traeger": ("traeger", T("Stahl des Trägers")),
          "stahl_tragend": ("tragend", T("Stahl des tragenden Bauteils")),
          "stahl_stab": ("stab", T("Stahl des Stabs")),
          "stahl_blech": ("blech", T("Stahl des Blechs")),
          "holz": ("holz", T("Holz")),
          "holz_2": ("holz_2", T("Zweites Holz")),
          "stahl_stuetze": ("stuetze", T("Stahl der Stütze")),
          "beton": ("beton", T("Beton")),
          "beton_2": ("beton_2", T("Beton über der Fuge")),
          "betonstahl": ("betonstahl", T("Betonstahl"))}


def bauen(art: "Bauteilart", eintrag: VerbindungEintrag, aufbau: Aufbau) -> Bauteil:
    """Die Verbindung des Kerns und ihre Nachweise -- siehe Dateikopf."""
    selbst, wo = eintrag, ort_von(eintrag)
    von = vom_knoten(eintrag, aufbau, wo) or von_stabenden(eintrag, aufbau, wo)
    if von is not None:
        eintrag = von.eingesetzt(eintrag)
    kombinationen = [k.fuer_den_kern() for k in eintrag.kombinationen if k.aktiv]
    wahlen, knoten = eintrag.wahlen(), None
    if eintrag.art is Verbindungsart.STAHLKNOTEN:
        knoten = knotenteile(eintrag, aufbau, von, wo)
        kombinationen, wahlen = list(knoten.kombinationen), {**wahlen, "glieder": knoten.glieder}
    verbindung = eintrag.art.klasse(
        name=eintrag.name, kennung=eintrag.kennung, praefix=f"{art.raum}.{eintrag.kennung}",
        stoffe={rolle: material_von(aufbau.baustoffe, eintrag, feld, wo, heisst)
                for feld, (rolle, heisst) in STOFFE.items() if wirkt(eintrag, feld)},
        kombinationen=kombinationen, vorgaben=eintrag.kernvorgaben(), **wahlen)
    verbindung.ins_rechenwerk(aufbau.werk)
    teil = Bauteil(selbst, art, verbindung)
    befund: Verbindungsbefund = aufbau.befund_im_aufbau(teil)
    if not befund.bereit:
        raise ProjektFehler(ohne_punkt(verbunden(befund.meldungen)), wo=wo, falsch=True, form=befund.form)
    teil.hinweise = list(befund.hinweise)
    if von is not None:
        teil.aus_system, teil.sammlung = von, von.sammlung()
        herleitung = von.herleitung(f"{verbindung.id}.aus_system", abschnitt=verbindung.abschnitt)
        aufbau.werk.registriere(herleitung)
        teil.vorab.append(herleitung.id)
        teil.hinweise = [*von.hinweise, *teil.hinweise]
    if knoten is not None:
        teil.hinweise = [*knoten.hinweise, *teil.hinweise]
        teil.sammlung = teil.sammlung or knoten.sammlung
        if knoten.offen:
            aufbau.ohne_nachweis(teil, wo, knoten.offen)
            return teil
    fehlt = eintrag.artteil.fehlt(eintrag) or befund.fehlt
    if fehlt:
        aufbau.ohne_nachweis(teil, wo, fehlt)
        return teil
    if not kombinationen:
        aufbau.ohne_nachweis(teil, wo, ohne_kombination(eintrag.kombinationen))
        return teil
    for n in verbindung.nachweise():
        aufbau.eintragen(teil, f"{art.name}_{n.FELD}", eintrag.kennung, n)
    return teil
