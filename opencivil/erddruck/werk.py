"""
opencivil/erddruck/werk.py -- eine Wand und ihr Erddruck im Rechenwerk.

VERANTWORTUNG:
Was eine Wand im Rechenwerk anmeldet: ihre Zahlen (:data:`VORGABEN`) -- in
der Maske die Kacheln «Wand», «Gelände und Auflast», «Grundwasser»,
«Erddruck» und «Bemessung», in der Herleitung je ein Kasten --, je Schicht
ihre Dicke (:data:`JE_SCHICHT`) und was sie von ihrem Boden liest
(:func:`aus_dem_boden`), mit Grundwasser die Raumlast seiner Flüssigkeit;
dazu die Prozedur, die daraus die Wand des Kerns baut
(:class:`~opencivil.erddruck.wand.Wand`), sie rechnet
(:func:`~opencivil.erddruck.wand.rechne`) und die Herleitung schreibt
(:mod:`~opencivil.erddruck.herleitung`).

DAS ERGEBNIS:
Der Befund (:class:`~opencivil.erddruck.wand.Befund`) kommt in die Lösung;
die Zeichnung liest ihn dort. Unter der Wand stehen ihre Bemessungswerte je
Meter als Kennzahlen (:class:`Erddruckrechnung`) -- einen Nachweis führt die
App nicht: der Erddruck ist eine Einwirkung auf ein anderes Bauteil, der
Erdwiderstand ein Widerstand für dessen Nachweis.

ERST PRÜFEN, DANN RECHNEN:
Ob die Wand rechnet, steht schon beim Bauen fest: :meth:`Erddruckwand.vorab`
rechnet sie mit den Zahlen des Rechenwerks, ohne Herleitung. Hält sie eine
Meldung an, bleibt sie ein unfertiges Bauteil, grau oder rot wie die
Meldung; sonst steht fest, welche Kennzahlen es gibt -- den Wasserdruck nur,
wo Wasser an der Wand drückt. Eine Kennzahl muss jede Rechnung belegen; ohne
diese Prüfung hätte eine Wand, die nicht rechnet, keine Zahl für sie.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, Mapping, Optional, Sequence, Tuple

from opencivil.core.berechnung import (
    Ausfuehrung, BerechnungsFehler, Eingabebezug, Eingaben, Kennzahlprozedur,
)
from opencivil.core.einheiten import (
    EINHEITSLOS, GRAD, KN_PRO_M, KN_PRO_M2, KN_PRO_M3, M, Einheit, Groesse,
)
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.rechenwerk import Rechenwerk
from opencivil.core.sprache import T
from opencivil.core.vorgaben import SCHICHT, Feld, Gruppe
from opencivil.core.wahl import Wahl
from opencivil.core.wert import WertDef
from opencivil.erddruck import herleitung
from opencivil.erddruck.wand import (
    GAMMA_ERDDRUCK, GAMMA_W, GAMMA_WASSER, MU, SIA_LASTBEIWERTE, Befund, Erddruckart, Schicht,
    Wand, Wandreibung, Zugzone, rechne,
)
from opencivil.geotechnik import erddruck as regeln
from opencivil.geotechnik.boden import RAUMLASTEN, Bodenwert, festigkeit
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.geotechnik.wasser import raumlast
from opencivil.material.basis import Baustoff

#: Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
THEMA = T("Erddruck")


class Grundwasser(Wahl):
    """Ob hinter der Wand Grundwasser steht -- dann mit seinem Spiegel in der Tiefe t_w."""

    OHNE = "ohne"
    MIT = "mit"

    @property
    def beschriftung(self) -> str:
        return {Grundwasser.OHNE: T("ohne", zusammenhang="wasser"),
                Grundwasser.MIT: T("mit", zusammenhang="wasser")}[self]

    @property
    def erklaerung(self) -> str:
        return {Grundwasser.OHNE: T("Hinter der Wand steht kein Grundwasser – oder tiefer als "
                                    "ihr Fuss"),
                Grundwasser.MIT: T("Ein Grundwasserspiegel hinter der Wand in der Tiefe t_w; "
                                   "darunter steht das Wasser hydrostatisch")}[self]


def _grundwasser(grundwasser: Grundwasser) -> Tuple[Feld, ...]:
    """Mit Grundwasser die Tiefe seines Spiegels."""
    if grundwasser is not Grundwasser.MIT:
        return ()
    return (Feld("t_w", "t_w", M, T("Tiefe des Grundwasserspiegels hinter der Wand"), 2,
                 beschriftung=T("Tiefe des Grundwassers"), schritt=0.5,
                 hinweis=T("Ab dem Kopf der Wand lotrecht nach unten; t_w = 0: das Wasser steht "
                           "bis zum Kopf")),)


def _erddruck(art: Erddruckart) -> Tuple[Feld, ...]:
    """Erhöht aktiv der Anteil μ des Wegs vom aktiven Erddruck zum Ruhedruck."""
    if art is not Erddruckart.ERHOEHT:
        return ()
    return (Feld("mu", r"\mu", EINHEITSLOS,
                 T("Anteil des Ruhedrucks am erhöhten aktiven Erddruck"), 2,
                 beschriftung=T("Anteil des Ruhedrucks"), schritt=0.1,
                 hinweis=T("e = e_a + μ · (e_0 − e_a): 0 ist der aktive Erddruck, 1 der Ruhedruck "
                           "– die Norm nennt keine Zahl")),)


def _bemessung(art: Erddruckart, grundwasser: Grundwasser) -> Tuple[Feld, ...]:
    """
    Der Lastbeiwert des Erddrucks oder, beim Erdwiderstand, sein
    Widerstandsbeiwert; mit Grundwasser der Lastbeiwert des Wasserdrucks.
    """
    if art is Erddruckart.PASSIV:
        felder = [Feld("gamma_M", r"\gamma_M", EINHEITSLOS,
                       T("Widerstandsbeiwert des Erdwiderstands"), 2, regeln.SIA_WIDERSTAND,
                       beschriftung=T("Widerstandsbeiwert"), schritt=0.05,
                       hinweis=T("R_d = R_k / γ_M"))]
    else:
        felder = [Feld("gamma_GQ", r"\gamma_{G,Q}", EINHEITSLOS,
                       T("Lastbeiwert des Erddrucks aus Boden und Auflast"), 2, SIA_LASTBEIWERTE,
                       beschriftung=T("Lastbeiwert des Erddrucks"), schritt=0.05,
                       hinweis=T("Grenzzustand Typ 2, ungünstig wirkend – auch für den Teil aus "
                                 "der veränderlichen Auflast"))]
    if grundwasser is Grundwasser.MIT:
        felder.append(Feld("gamma_W", r"\gamma_W", EINHEITSLOS,
                           T("Lastbeiwert des Wasserdrucks"), 2, SIA_LASTBEIWERTE,
                           beschriftung=T("Lastbeiwert des Wassers"), schritt=0.05,
                           hinweis=T("Grenzzustand Typ 2, ungünstig wirkend")))
    return tuple(felder)


#: Die Zahlen einer Wand, je Gruppe eine Kachel der Maske und ein Kasten der
#: Herleitung (:mod:`opencivil.core.vorgaben`) -- je nur, was nach den Wahlen gilt.
VORGABEN = (
    Gruppe(T("Wand"), lambda: (
        Feld("H", "H", M, T("Höhe der Wand"), 2, beschriftung=T("Höhe"), schritt=0.5,
             hinweis=T("Lotrecht vom Kopf bis zum Fuss")),
        Feld("alpha", r"\alpha", GRAD, T("Neigung der Wand gegen die Lotrechte"), 1,
             regeln.KAP_COULOMB, beschriftung=T("Neigung der Wand"), schritt=5,
             hinweis=T("Positiv, wo der Kopf der Wand über den Boden hängt")),
    )),
    Gruppe(T("Gelände und Auflast"), lambda: (
        Feld("beta", r"\beta", GRAD, T("Neigung des Geländes hinter der Wand"), 1,
             regeln.KAP_COULOMB, beschriftung=T("Neigung des Geländes"), schritt=5,
             hinweis=T("Positiv, wo das Gelände von der Wand weg steigt")),
        Feld("q_G", "q_G", KN_PRO_M2, T("Ständige Auflast auf dem Gelände"), 1, regeln.KAP_AUFLAST,
             beschriftung=T("Ständige Auflast"), schritt=5,
             hinweis=T("Gleichmässig und unbegrenzt, je m² Grundriss")),
        Feld("q_Q", "q_Q", KN_PRO_M2, T("Veränderliche Auflast auf dem Gelände"), 1,
             regeln.KAP_AUFLAST, beschriftung=T("Veränderliche Auflast"), schritt=5,
             hinweis=T("Gleichmässig und unbegrenzt, je m² Grundriss – etwa Verkehr")),
    )),
    Gruppe(T("Grundwasser"), _grundwasser, nach=("grundwasser",)),
    Gruppe(T("Erddruck"), _erddruck, nach=("art",)),
    Gruppe(T("Bemessung"), _bemessung, nach=("art", "grundwasser")),
)

#: Die Zahl jeder Schicht, mit ihrer Nummer -- in der Herleitung ein Kasten je
#: Schicht, in der Maske eine Zeile; nach der Dicke, was sie von ihrem Boden
#: liest (:func:`aus_dem_boden`).
JE_SCHICHT = (
    Gruppe(SCHICHT, lambda: (
        Feld("d", "d", M, T("Dicke der #"), 2, beschriftung=T("Dicke"), schritt=0.5),
    )),
)


def aus_dem_boden(verhalten: Verhalten) -> Tuple[Feld, ...]:
    """
    Was eine Schicht hinter der Wand von ihrem Boden liest, seine Kennwerte
    unter ihrem Namen (:class:`~opencivil.geotechnik.boden.Bodenwert`): die
    Raumlasten über und unter dem Wasser und die Festigkeit nach ihrem
    Verhalten -- drainiert φ'_k und c'_k, undrainiert s_u,k.
    """
    return (*RAUMLASTEN, *festigkeit(verhalten))


@dataclass(frozen=True)
class Bodenschicht:
    """Eine Schicht hinter der Wand, wie das Projekt sie beschreibt: ihr Boden ist ein Material."""

    name: str
    d: Groesse
    boden: Baustoff
    verhalten: Verhalten = Verhalten.DRAINIERT


class Erddruckrechnung(Kennzahlprozedur):
    """
    Die Wand gerechnet und aufgeschrieben. Ihre Kennzahlen sind die
    Bemessungswerte, die die Herleitung zuletzt schreibt -- unter derselben
    Kennung, so führt die Zusammenfassung zu ihrer Zeile. Den Wasserdruck
    nur ``mit_wasserdruck``: wo Wasser an der Wand drückt -- sonst schreibt
    ihn auch die Herleitung nicht (:meth:`Erddruckwand.vorab`).
    """

    def __init__(self, wand: "Erddruckwand", mit_wasserdruck: bool) -> None:
        self.wand = wand
        basis = f"{wand.id}.erddruck"
        dazu = self.anlegen(basis)
        if wand.art is Erddruckart.PASSIV:
            dazu("R_hd", "R_{h,d}", KN_PRO_M, T("Erdwiderstand waagrecht, Bemessungswert"),
                 T("Erdwiderstand waagrecht"),
                 T("Bemessungswert je Meter Wand: R_h,k / γ_M, ohne die veränderliche Auflast"))
            dazu("R_vd", "R_{v,d}", KN_PRO_M, T("Erdwiderstand lotrecht, Bemessungswert"),
                 T("Erdwiderstand lotrecht"),
                 T("Bemessungswert je Meter Wand: R_v,k / γ_M; positiv, wo der Boden die Wand "
                   "nach unten zieht"))
        else:
            dazu("E_hd", "E_{h,d}", KN_PRO_M, T("Erddruck waagrecht, Bemessungswert"),
                 T("Erddruck waagrecht"),
                 T("Bemessungswert je Meter Wand, aus Boden und Auflast, mit γ_G,Q"))
            dazu("E_vd", "E_{v,d}", KN_PRO_M, T("Erddruck lotrecht, Bemessungswert"),
                 T("Erddruck lotrecht"),
                 T("Bemessungswert je Meter Wand, mit γ_G,Q; positiv, wo der Boden die Wand nach "
                   "unten zieht"))
        if mit_wasserdruck:
            dazu("W_hd", "W_{h,d}", KN_PRO_M, T("Wasserdruck waagrecht, Bemessungswert"),
                 T("Wasserdruck waagrecht"), T("Bemessungswert je Meter Wand, mit γ_W"))
        super().__init__(basis, bezuege=[Eingabebezug(k, d.id) for k, d in wand.definitionen.items()],
                         titel=T("Erddruck"), abschnitt=wand.abschnitt())

    def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        befund = rechne(self.wand.wand_aus(e.g))
        herleitung.schreiben(p, befund, self.id)
        if not befund.gerechnet:
            # Kommt nicht vor: dieselben Zahlen hat schon das Bauen gerechnet.
            raise BerechnungsFehler(self.id, T("Die Wand rechnet nicht, obwohl sie beim Bauen "
                                               "rechnete."))
        d = befund.bemessung
        kraefte = ({"R_hd": d.boden.h, "R_vd": d.boden.v} if self.wand.art is Erddruckart.PASSIV
                   else {"E_hd": d.erddruck.h, "E_vd": d.erddruck.v})
        if "W_hd" in self.d:
            kraefte["W_hd"] = d.wasser.h
        ergebnis: Dict[str, Groesse] = {}
        for kurz, kraft in kraefte.items():
            self._belegen(ergebnis, kurz, Groesse(kraft, KN_PRO_M).si)
        return Ausfuehrung(ergebnis, (), befund)


class Erddruckwand(Rechenobjekt):
    """Eine Wand mit dem Boden dahinter, fertig für das Rechenwerk."""

    WAS = T("Erddruck")

    def __init__(self, *, name: str, kennung: str, praefix: str, art: Erddruckart,
                 wandreibung: Wandreibung, zugzone: Zugzone, grundwasser: Grundwasser,
                 schichten: Sequence[Bodenschicht], wasser: Optional[Baustoff],
                 vorgaben: Mapping[str, Groesse]) -> None:
        """
        ``vorgaben`` je Feld der :data:`VORGABEN` seine Zahl, wie sie
        eingegeben ist; ``wasser`` die Flüssigkeit des Grundwassers -- nur mit
        Grundwasser gebraucht.
        """
        self.name = name
        self.kennung = kennung
        self.id = praefix
        self.art = art
        """Danach richten sich die Gruppen «Erddruck» und «Bemessung» der Vorgaben."""
        self.wandreibung, self.zugzone = wandreibung, zugzone
        self.grundwasser = grundwasser
        """Danach richten sich die Gruppen «Grundwasser» und «Bemessung»."""
        self.schichten = list(schichten)
        self.wasser = wasser if grundwasser is Grundwasser.MIT else None
        self.definitionen: Dict[str, WertDef] = {}
        self.berechnungen = []
        for gruppe in VORGABEN:
            for f in gruppe.fuer(self):
                d, vorgabe = f.vorgabe(self.id, self.abschnitt(), gruppe.titel, vorgaben[f.kurz])
                self.definitionen[f.kurz] = d
                self.berechnungen.append(vorgabe)
        for i, s in enumerate(self.schichten, start=1):
            kasten = T("Schicht {nummer}: {name}", nummer=i, name=s.name)
            for gruppe in JE_SCHICHT:
                for f in gruppe.fuer(s):
                    d, vorgabe = f.nummeriert(i).vorgabe(self.id, self.abschnitt(), kasten,
                                                         getattr(s, f.kurz))
                    self.definitionen[d.kurzname] = d
                    self.berechnungen.append(vorgabe)
            for f in aus_dem_boden(s.verhalten):
                wert = Bodenwert(f.nummeriert(i), self.id, self.abschnitt(), kasten, s.boden, f.kurz)
                self.definitionen[wert.ausgabe.kurzname] = wert.ausgabe
                self.berechnungen.append(wert)
        if self.wasser is not None:
            d_w, gamma_w = raumlast(self.id, self.abschnitt(), self.wasser)
            self.definitionen["gamma_w"] = d_w
            self.berechnungen.append(gamma_w)
        self.rechnung: Optional[Erddruckrechnung] = None
        """
        Die Prozedur, die die Wand rechnet -- ihr Befund ist der Befund des
        Kerns. Es gibt sie erst nach :meth:`vorab`, und nur, wenn die Wand
        rechnet. Sie meldet sich mit ihren Kennzahlen an
        (:meth:`~opencivil.projekt.aufbau.kern.Aufbau.kennzahlen_eintragen`),
        nicht unter :attr:`berechnungen`.
        """

    @property
    def baustoffe(self) -> Sequence[Baustoff]:
        stoffe = {id(s.boden): s.boden for s in self.schichten}
        return (*stoffe.values(), *((self.wasser,) if self.wasser is not None else ()))

    def abschnitt(self) -> Abschnitt:
        return Abschnitt(T("Erddruck: {name}", name=self.name), self.id, thema=THEMA)

    def vorab(self, werk: Rechenwerk) -> Befund:
        """
        Die Wand gerechnet, wie das Rechenwerk sie rechnen wird -- mit seinen
        Zahlen, samt Überschreibungen der Materialien, aber ohne Herleitung:
        ob sie rechnet, und ob Wasser an ihr drückt. Rechnet sie, steht
        danach ihre Rechnung fest (:attr:`rechnung`). Erst wenn die Wand im
        Werk steht (:meth:`ins_rechenwerk`).
        """
        ids = {kurz: d.id for kurz, d in self.definitionen.items()}
        werte = werk.loese(*ids.values(), ohne_herleitung=True).werte
        befund = rechne(self.wand_aus(lambda kurz: werte[ids[kurz]].groesse))
        if befund.gerechnet:
            self.rechnung = Erddruckrechnung(
                self, mit_wasserdruck=befund.charakteristisch.wasser.h > 0.0)
        return befund

    def wand_aus(self, g: Callable[[str], Groesse]) -> Wand:
        """
        Die Wand des Kerns, aus den Zahlen ``g(kurzname)``, wie das
        Rechenwerk sie liefert -- mit Überschreibungen.
        """
        def zahl(kurz: str, einheit: Einheit) -> float:
            return g(kurz).in_einheit(einheit)

        def falls(kurz: str, einheit: Einheit, sonst: float) -> float:
            return zahl(kurz, einheit) if kurz in self.definitionen else sonst

        schichten = tuple(
            Schicht(name=s.name, dicke=zahl(f"d_{i}", M), gamma=zahl(f"gamma_{i}", KN_PRO_M3),
                    gamma_g=zahl(f"gamma_g_{i}", KN_PRO_M3), verhalten=s.verhalten,
                    boden=s.boden.name,
                    **{f.kurz: zahl(f"{f.kurz}_{i}", f.einheit) for f in festigkeit(s.verhalten)})
            for i, s in enumerate(self.schichten, start=1))
        mit_wasser = self.wasser is not None
        return Wand(hoehe=zahl("H", M), schichten=schichten, art=self.art,
                    alpha=zahl("alpha", GRAD), beta=zahl("beta", GRAD),
                    wandreibung=self.wandreibung, zugzone=self.zugzone,
                    mu=falls("mu", EINHEITSLOS, MU),
                    q_staendig=zahl("q_G", KN_PRO_M2), q_veraenderlich=zahl("q_Q", KN_PRO_M2),
                    grundwasser=zahl("t_w", M) if mit_wasser else None,
                    gamma_w=falls("gamma_w", KN_PRO_M3, GAMMA_W),
                    gamma_erddruck=falls("gamma_GQ", EINHEITSLOS, GAMMA_ERDDRUCK),
                    gamma_wasser=falls("gamma_W", EINHEITSLOS, GAMMA_WASSER),
                    gamma_m=falls("gamma_M", EINHEITSLOS, regeln.GAMMA_M))


def befund_von(loesung: Any, wand: Erddruckwand) -> Optional[Befund]:
    """Der Befund einer Wand in einer Lösung -- None, solange sie nicht gerechnet ist."""
    return loesung.befunde.get(wand.rechnung.id)

