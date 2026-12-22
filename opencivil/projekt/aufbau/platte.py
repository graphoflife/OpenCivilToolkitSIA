"""
opencivil/projekt/aufbau/platte.py -- eine Platte wird Rechnung.

VERANTWORTUNG:
Aus einem :class:`~opencivil.projekt.platte.QuerschnittEintrag` der
Plattenquerschnitt und alle Nachweise, die an ihm haengen: M-N, Querkraft,
die Nachweise je x-Lage, die Stahlspannungen, Verformung und Knicken, die
konstruktiven Regeln, dazu Vergroesserungsfaktor und Kennzahlen.
Nachgewiesen wird nur die Tragrichtung x (:func:`bauen`); allein die
konstruktiven Regeln sehen auch die y-Lagen an.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Mapping, Optional, Sequence

from opencivil.core.einheiten import KNM, KN_PRO_M, MM
from opencivil.core.sprache import T
from opencivil.material.basis import Baustoff
from opencivil.nachweis.biegung_normalkraft import (
    Bemessungslinie, BiegungNormalkraft, Schnittgroessen,
)
from opencivil.nachweis.duktilitaet import Duktilitaet
from opencivil.nachweis.knicken import Knicken
from opencivil.nachweis.konstruktive_regeln import KonstruktiveRegeln
from opencivil.nachweis.fehlende_bewehrung import Ausgefallen, FehlendeBewehrung
from opencivil.nachweis.mindestbewehrung import ZwaengungBiegung, ZwaengungNormalkraft
from opencivil.nachweis.spannungsbegrenzung import Gebrauchsfall, PlattenStellen
from opencivil.nachweis.resistenzlinie import SCHRITTE, SCHRITTE_SUCHE
from opencivil.nachweis.verformung import Vergroesserungsfaktor, Verformung, Verformungsfall
from opencivil.nachweis.kennzahlen import Plattenkennzahlen
from opencivil.nachweis.sproedes_versagen import SproedesVersagen
from opencivil.nachweis.sproedes_versagen_zug import SproedesVersagenZug
from opencivil.nachweis.querkraft import Querkraft, Querkraftfall
from opencivil.nachweis.querkraft_buegel import QuerkraftMitBuegeln
from opencivil.nachweis.querkraft_ohne_buegel import QuerkraftOhneBuegel
from opencivil.querschnitt.platte import (
    Bewehrungslage, Plattenquerschnitt, Richtung, stapelhoehe,
)
from opencivil.projekt.eintraege import KombinationEintrag, VerformungsfallEintrag
from opencivil.projekt.felder import als_groesse
from opencivil.projekt.meldung import ProjektFehler, ort_von
from opencivil.projekt.platte import QuerschnittEintrag

from opencivil.projekt.aufbau.kern import (
    Aufbau, Bauteil, knickfall, material_von, spannungsfaelle, spannungsnachweise, stoffe_von,
)

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart

#: Die Felder ihrer Nachweise, in der Folge der Herleitung
#: (:attr:`~opencivil.projekt.aufbau.Bauteilart.felder`). Der Schluessel ist
#: die Kennung, ``q1`` oder je Richtung ``q1.x`` -- die Richtung steht noch
#: darin, damit Wert-IDs in abgelegten Berichten nicht wechseln. ``fehlende``
#: rechnet nichts: eine Richtung ohne Bewehrung mit Einwirkungen bekommt so
#: eine Zeile mit Erfuellungsgrad null statt gar keiner.
FELDER = ("nachweise", "querkraft", "duktilitaet", "fehlende", "rissnormalkraft", "sproede",
          "sproede_zug", "zwaengung_biegung", "spannung_riss", "spannung", "verformung",
          "knicken", "konstruktion")


def bauen(art: "Bauteilart", eintrag: QuerschnittEintrag, aufbau: Aufbau) -> Bauteil:
    """
    Eine Platte: der Querschnitt und alle Nachweise, die an ihm haengen --
    ohne jede Bewehrung keiner, nur ein Hinweis (:meth:`Aufbau.unfertig`).

    Nachgewiesen wird nur die Tragrichtung x. Die y-Lagen stehen im
    Querschnitt -- sie tragen zum Bewehrungsgehalt bei und druecken die
    statische Hoehe von x nach innen --, aber kein Nachweis fragt nach ihnen.
    Vorher lief hier alles doppelt, einmal je Richtung, und die Haelfte der
    Tabelle handelte von einer Richtung, fuer die niemand Schnittgroessen
    hatte.
    """
    querschnitt = _querschnitt(eintrag, aufbau.baustoffe, praefix=f"{art.raum}.{eintrag.kennung}")
    if querschnitt is None:
        raise ProjektFehler(T("noch keine Bewehrung."), wo=ort_von(eintrag))
    querschnitt.ins_rechenwerk(aufbau.werk)
    stoffe = stoffe_von(aufbau, querschnitt.baustoffe)
    # Bewehrungsmass und Distanzhalter stehen als Kennzahlen da, auch bei
    # einer Platte ohne Nachweis -- ihr Lagenaufbau rechnet darum immer.
    teil = Bauteil(eintrag, art, querschnitt,
                   weitere_ziele=[f"{querschnitt.id}.lagenaufbau"],
                   kennzahlen=list(querschnitt.kennzahlen))
    schnell = aufbau.schnell

    richtung = Richtung.X
    kennung_x = f"{eintrag.kennung}.x"
    aktiv = [k for k in eintrag.kombinationen if k.aktiv]

    if richtung not in querschnitt.richtungen_mit_bewehrung:
        if aktiv:
            # Ohne Bewehrung laesst sich hier nichts aufstellen. Der
            # Nachweis entfiel frueher stillschweigend; wer eine Einwirkung
            # angegeben hatte, fand sie nirgends wieder.
            aufbau.eintragen(teil, "fehlende", kennung_x, FehlendeBewehrung(
                querschnitt, richtung, _ausgefallene(aktiv, richtung)))
        if eintrag.knickfaelle:
            aufbau.warnen(teil.raum,
                          T("Platte '{eintrag.name}': ohne x-Bewehrung kein Knicknachweis.",
                            eintrag=eintrag))
        if eintrag.verformung.faelle:
            aufbau.warnen(teil.raum,
                          T("Platte '{eintrag.name}': ohne x-Bewehrung kein Verformungsnachweis.",
                            eintrag=eintrag))
    else:
        # Auch ohne V_Ed: dann still, nur fuer das Diagramm und die Kennzahlen.
        # Welcher Ansatz gilt, entscheidet allein, ob die Platte Buegel traegt.
        # Mit Buegeln zieht die Querkraft an der Laengsbewehrung; darum steht
        # sie vor M-N, ohne Buegel danach: dort braucht sie M_Rd(N_Ed).
        faelle = [
            Querkraftfall(name=k.name, **{f: als_groesse(k, f) for f in ("V_Ed", "M_Ed", "N_Ed")})
            for k in aktiv if k.V_Ed]
        buegel = (QuerkraftMitBuegeln(querschnitt, faelle, richtung)
                  if querschnitt.hat_buegel else None)

        # Der M-N-Nachweis entsteht auch ohne Schnittgroessen: seine
        # Eckwerte gehoeren dem Querschnitt, nicht der Einwirkung, und der
        # Nachweis gegen sproedes Versagen haelt M_Rd(N=0) dagegen. Ohne die
        # Vergleichslinie, wenn schnell gerechnet wird: sie kostet fast die
        # ganze Zeit dieses Nachweises und wird allein im Diagramm gebraucht.
        # Wer schnell rechnet, sucht eine Bewehrung und sieht dabei kein
        # Diagramm an.
        nachweis = BiegungNormalkraft(
            querschnitt, [_kombination(k) for k in aktiv], richtung,
            wahl=eintrag.tragsicherheit_wahl.wahl(stoffe), mit_vergleich=not schnell,
            schritte=SCHRITTE_SUCHE if schnell else SCHRITTE, laengszug=buegel)
        aufbau.eintragen(teil, "nachweise", kennung_x, nachweis)
        # Wo die Norm M_Rd verlangt, gleich, womit M-N rechnet.
        bemessung = Bemessungslinie.zu(nachweis)
        if bemessung is not nachweis:
            aufbau.werk.registriere(bemessung)

        _lagennachweise(eintrag, querschnitt, richtung, bemessung, aufbau, teil)
        spannungsnachweise(
            eintrag, PlattenStellen(querschnitt, richtung), lambda art: eintrag.kombinationen,
            lambda name, k, faktor: Gebrauchsfall(name=name, M_Ed=faktor * als_groesse(k, "M_Ed"),
                                                   N_Ed=faktor * als_groesse(k, "N_Ed")),
            praefix="", kennung=kennung_x, aufbau=aufbau, teil=teil)

        # Der Vergroesserungsfaktor gehoert der Platte, nicht einem Fall: er
        # rechnet immer, als Kennzahl, und der Verformungsnachweis liest ihn.
        faktor = Vergroesserungsfaktor(querschnitt, kriechzahl=eintrag.verformung.kriechzahl)
        aufbau.werk.registriere(faktor)
        verformungsfaelle = [f for f in eintrag.verformung.faelle if f.aktiv]
        if verformungsfaelle:
            aufbau.eintragen(teil, "verformung", eintrag.kennung, Verformung(
                querschnitt, [_verformungsfall(f) for f in verformungsfaelle],
                faktor=faktor,
                unter_zug=any(k.N_Ed > 0.0 for k in aktiv)))

        querkraft = buegel or QuerkraftOhneBuegel(querschnitt, faelle, richtung, bemessung)
        aufbau.eintragen(teil, "querkraft", kennung_x, querkraft)

        # Was die Platte aufnimmt, ohne Einwirkung -- immer (Benutzer,
        # 2026-10-16). Am Ende der Platte, nach ihren Nachweisen.
        kennzahlen = Plattenkennzahlen(querschnitt, bemessung, querkraft)
        aufbau.werk.registriere(kennzahlen)
        aufbau.kennzahlen[eintrag.kennung] = kennzahlen
        teil.weitere_ziele += [faktor.id, kennzahlen.id]
        teil.kennzahlen += faktor.kennzahlen + kennzahlen.kennzahlen

        knickfaelle = [k for k in eintrag.knickfaelle if k.aktiv]
        if knickfaelle:
            aufbau.eintragen(teil, "knicken", eintrag.kennung, Knicken(
                querschnitt, [knickfall(k) for k in knickfaelle],
                nachweis, verformung=eintrag.knicken_wahl_verformung.wahl(stoffe),
                widerstand=eintrag.knicken_wahl_widerstand.wahl(stoffe), schnell=schnell))

    # Ausserhalb des Blocks fuer x: der lichte Abstand gilt in jeder Lage,
    # und ein Buegel braucht keine x-Bewehrung, um zu wenig zu sein. Nach
    # einer Einwirkung fragen die Regeln nicht.
    regeln = KonstruktiveRegeln(querschnitt)
    regeln.still = not eintrag.konstruktion
    aufbau.eintragen(teil, "konstruktion", eintrag.kennung, regeln)

    spannungsfaelle(eintrag, stoffe, aufbau)

    if not eintrag.kombinationen:
        aufbau.warnen(teil.raum, T("Platte '{eintrag.name}': keine Schnittgrössen → kein "
                                   "Tragsicherheitsnachweis.", eintrag=eintrag))
    return teil


def _lagennachweise(eintrag: QuerschnittEintrag, querschnitt: Plattenquerschnitt,
                    richtung: Richtung, linie: BiegungNormalkraft,
                    aufbau: Aufbau, teil: Bauteil) -> None:
    """
    Die Nachweise je x-Lage: sproedes Versagen unter Biegung und unter Zug,
    Zwaengung auf Biegung und auf Normalkraft, Duktilitaet.

    Die x-Lagen von unten nach oben; in die Zusammenfassung kommt die
    unguenstigere. Ausgeschaltet heisst still -- gerechnet wird trotzdem,
    damit ein Hinweis stehen kann.

    **Eine Lage ohne Stahl lassen sproedes Versagen, Zwaengung auf Biegung
    und Duktilitaet weg** (Benutzer, 2026-10-19): sie wird nicht
    nachgewiesen und steht nicht in der Tabelle. Bis dahin bekam sie ein
    Urteil «ohne Bewehrung → kein Nachweis», das als nicht erfuellt zaehlte --
    eine Platte nur mit unterer Bewehrung galt so als nicht erfuellt. Die
    Zwaengung auf Normalkraft und das sproede Versagen unter Zug waehlen
    ihre Lagen selbst und pruefen jede.
    """
    lagen = [l.nummer for l in querschnitt.lagen if l.richtung is richtung and l.vorhanden]
    if not lagen:
        return
    kennung_x = f"{eintrag.kennung}.x"

    sproede = SproedesVersagen(querschnitt, richtung, lagen, linie)
    sproede.still = not eintrag.sproede
    aufbau.eintragen(teil, "sproede", kennung_x, sproede)
    zug = SproedesVersagenZug(querschnitt, richtung)
    zug.still = not eintrag.sproede_zug
    aufbau.eintragen(teil, "sproede_zug", kennung_x, zug)

    biegung = ZwaengungBiegung(
        querschnitt, richtung, lagen,
        anforderung=eintrag.rissanforderung,
        kriechzahl=eintrag.zwaengung_biegung_kriechzahl)
    biegung.still = not eintrag.zwaengung_biegung
    aufbau.eintragen(teil, "zwaengung_biegung", kennung_x, biegung)

    zwang = ZwaengungNormalkraft(
        querschnitt, richtung,
        anforderung=eintrag.rissanforderung,
        begrenzt=eintrag.zwaengung_begrenzt)
    zwang.still = not eintrag.zwaengung
    aufbau.eintragen(teil, "rissnormalkraft", kennung_x, zwang)

    duktilitaet = Duktilitaet(querschnitt, lagen, beiwert=eintrag.x_d_max)
    duktilitaet.still = not eintrag.duktilitaet
    aufbau.eintragen(teil, "duktilitaet", eintrag.kennung, duktilitaet)


def _querschnitt(
    eintrag: QuerschnittEintrag, baustoffe: Mapping[str, Baustoff], *, praefix: str
) -> Optional[Plattenquerschnitt]:
    """
    Der Querschnitt der Platte -- ``None`` ohne jede Bewehrung: ohne sie
    gibt es keinen Widerstand.

    Passen Ueberdeckungen und Lagen nicht in die Dicke, rechnet die Platte
    nicht und sagt es (Benutzer, 2026-11-19). Bis dahin rechnete sie mit
    h = 80 mm und ⌀12 in jeder Lage: die oberen und unteren Lagen kreuzten
    sich, dastand «Höhe der Distanzhalter −28 mm», und M_Rd wurde gerechnet.
    Geprueft beim Bauen und nicht in den Regeln der Platte: vor der
    Bewehrungssuche prueft niemand das (``vorab_pruefen`` baut nicht) -- sie
    soll eine zu dicke Bewehrung ersetzen koennen, und eine, die nicht
    passt, ist fuer sie ein Nein.
    """
    wo = ort_von(eintrag)
    beton_stoff = material_von(baustoffe, eintrag, "beton", wo, T("Beton"))
    # Ein Stahl fuer die ganze Platte, Lagen und Buegel (Benutzer, 2026-10-24)
    # -- auch fuer eine leere Lage: ihr Stahl erscheint nur, wo die
    # Mindestbewehrung sie als leer meldet.
    stahl = material_von(baustoffe, eintrag, "stahl", wo, T("Stahl"))

    lagen: List[Bewehrungslage] = []
    for nummer, lage in enumerate(eintrag.lagen, start=1):
        lagen.append(Bewehrungslage(
            nummer=nummer,
            richtung=eintrag.richtung_von(nummer),
            stahl=stahl,
            grund=lage.grund.als_posten(),
            zulage=lage.zulage.als_posten(),
            unguenstig=lage.unguenstig,
        ))

    if not any(l.vorhanden for l in lagen):
        return None
    stapel = (eintrag.ueberdeckung_unten + eintrag.ueberdeckung_oben
              + stapelhoehe(lagen).in_einheit(MM))
    if stapel > eintrag.h:
        raise ProjektFehler(
            T("Überdeckungen und Lagen ergeben zusammen {stapel:g} mm – mehr als die Dicke h = "
              "{eintrag.h:g} mm; die oberen und unteren Lagen kreuzten sich.",
              stapel=stapel, eintrag=eintrag), wo=wo,
            falsch=True)

    buegel = eintrag.querkraftbewehrung
    # Jede Zahl in der Einheit ihres Feldes.
    return Plattenquerschnitt(
        name=eintrag.name,
        beton=beton_stoff,
        lagen=lagen,
        **{f: als_groesse(eintrag, f) for f in (
            "h", "b", "ueberdeckung_unten", "ueberdeckung_oben", "d_max", "einlagenhoehe", "k_c")},
        querkraftbewehrung=buegel.als_bewehrung(stahl) if buegel.vorhanden else None,
        praefix=praefix,
    )


def _verformungsfall(f: VerformungsfallEintrag) -> Verformungsfall:
    """Ein Verformungsfall aus seiner Beschreibung -- jede Zahl in der Einheit ihres Feldes."""
    return Verformungsfall(name=f.name, w=als_groesse(f, "w"), laenge=als_groesse(f, "laenge"),
                           zugseite=f.zugseite)


def _ausgefallene(
    kombinationen: Sequence[KombinationEintrag], richtung: Richtung
) -> List[Ausgefallen]:
    """
    Welche Nachweise in dieser unbewehrten Richtung ausfallen.

    Je Kombination der M-N-Nachweis, und wo eine Querkraft angegeben ist,
    auch der Querkraftnachweis: ohne Bewehrung gibt es keine statische
    Hoehe, also auch keinen Querkraftwiderstand. Beide Zeilen gehoeren in
    die Tabelle -- eine davon wegzulassen hiesse, die Luecke nur zur
    Haelfte zu schliessen.
    """
    r = richtung.value
    # Erst alle M-N, dann alle Querkraft -- dieselbe Folge wie bei den
    # Richtungen, die wirklich gerechnet werden. Zeilen derselben Art
    # gehoeren beieinander.
    return [
        Ausgefallen(
            art="M-N", langname=BiegungNormalkraft.THEMA,
            fall=k.name,
            symbol=f"M_{{Rd,{r}}}",
            einwirkung_symbol=f"M_{{Ed,{r}}}",
            einwirkung=als_groesse(k, "M_Ed"), einheit=KNM)
        for k in kombinationen
    ] + [
        Ausgefallen(
            art="V", langname=Querkraft.THEMA, fall=k.name,
            symbol=f"V_{{Rd,{r}}}",
            einwirkung_symbol=f"V_{{Ed,{r}}}",
            einwirkung=abs(als_groesse(k, "V_Ed")), einheit=KN_PRO_M)
        for k in kombinationen if k.V_Ed
    ]


def _kombination(eintrag: KombinationEintrag) -> Schnittgroessen:
    """Eine Einwirkung -- welche Massstaebe es gibt, prueft ihr Feld."""
    return Schnittgroessen(
        name=eintrag.name,
        M_Ed=als_groesse(eintrag, "M_Ed"),
        N_Ed=als_groesse(eintrag, "N_Ed"),
        art=eintrag.art,
    )
