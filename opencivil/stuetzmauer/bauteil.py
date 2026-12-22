"""
opencivil/stuetzmauer/bauteil.py -- eine Stützmauer im Rechenwerk.

VERANTWORTUNG:
Was eine Stützmauer im Rechenwerk anmeldet: ihre Zahlen (:data:`VORGABEN`,
je Gruppe eine Kachel der Maske und ein Kasten der Herleitung), je Schicht
ihre Dicke und was sie von ihrem Boden liest -- wie beim Erddruck
(:mod:`opencivil.erddruck.werk`) --, die Raumlast des Wassers, M_E des
Bodens unter der Sohle und g; dazu die Prozedur, die daraus die Mauer des
Kerns baut (:class:`~.kraefte.Mauer`), je nach :class:`~.geometrie.Bauart`
mit ihrer Bewehrung (:class:`~.schnitte.Bewehrung`) oder ihren Fugen
(:class:`~.fugen.Fuge`), sie rechnet und die Herleitung schreibt
(:mod:`.herleitung`). Ihr Befund (:class:`~.kraefte.Befund`) kommt
in die Lösung: die Nachweise, die Einträge, die sie bindet, und die
Zeichnung lesen ihn dort.

EINHEITEN:
Die Vorgaben in den Einheiten ihrer Felder, der Kern in m und kN.
"""

from __future__ import annotations

from typing import List, Mapping, Optional, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Eingabebezug, Eingaben
from opencivil.core.einheiten import (
    EINHEITSLOS, GRAD, KN_PRO_M, KN_PRO_M2, KN_PRO_M3, KNM_PRO_M, M, MM, MN_PRO_M2, Einheit,
    Groesse,
)
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.rechenobjekt import Bauteilprozedur, Rechenobjekt
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.erddruck.wand import SIA_LASTBEIWERTE, Schicht
from opencivil.erddruck.werk import JE_SCHICHT, Bodenschicht, Grundwasser, aus_dem_boden
from opencivil.fundament.bauteil import REFERENZ_GAMMA_KIPPEN
from opencivil.fundament.pressung import steifigkeit
from opencivil.geotechnik import erddruck as regeln
from opencivil.geotechnik.boden import Bodenwert, festigkeit
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.geotechnik.wasser import raumlast
from opencivil.material.basis import Baustoff, erdbeschleunigung
from opencivil.nachweis import ueberdeckung
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.stuetzmauer import schnitte
from opencivil.stuetzmauer.fugen import Fugenflaeche, fugen
from opencivil.stuetzmauer.geometrie import Bauart, Gewichtsform, Winkelform
from opencivil.stuetzmauer.kraefte import (
    Befund, Beiwerte, Kopflast, Mauer, Mauerdruck, Wasserstand, rechne,
)
from opencivil.stuetzmauer.schnitte import Bewehrung, Laengslage, Lage

#: Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
THEMA = T("Stützmauer")

REFERENZ_GAMMA_INF = "SIA 267:2013, 12.5.2.4, (82)"
REFERENZ_WASSER = "SIA 267:2013, 12.5.2.1, (80), (81)"

#: Was die Rechnung und die Nachweise je Bauart vom Beton und vom Betonstahl lesen.
BETON = {Bauart.WINKEL: ("f_ck", "f_ctm", "f_cd", "tau_cd", "E_cm", "rho_sb"),
         Bauart.GEWICHT: ("f_cd", "tau_cd", "rho_c")}
STAHL = {Bauart.WINKEL: ("f_yd", "f_yk", "E_s"), Bauart.GEWICHT: ()}

#: Die Form des Kerns je Bauart, und ihre Dichte.
FORM = {Bauart.WINKEL: Winkelform, Bauart.GEWICHT: Gewichtsform}
DICHTE = {Bauart.WINKEL: "rho_sb", Bauart.GEWICHT: "rho_c"}


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _form(bauart: Bauart) -> List[Feld]:
    hoehe = Feld("H", "H", M, T("Höhe der Mauer von der Sohle bis zur Oberkante"), 2,
                 beschriftung=T("Höhe"), schritt=0.25,
                 hinweis=T("Von der Sohle bis zur Oberkante der Wand"))
    if bauart is Bauart.GEWICHT:
        return [
            hoehe,
            Feld("d_o", "d_o", M, T("Breite der Mauer oben"), 2, beschriftung=T("Breite oben"),
                 schritt=0.05),
            Feld("a_V", "a_V", M, T("Ausladung der Vorderseite nach unten"), 2,
                 beschriftung=T("Ausladung vorn"), schritt=0.1,
                 hinweis=T("So viel weiter vorn als oben steht die Vorderseite an der Sohle")),
            Feld("a_H", "a_H", M, T("Ausladung der Rückseite nach unten"), 2,
                 beschriftung=T("Ausladung hinten"), schritt=0.1,
                 hinweis=T("So viel weiter hinten als oben steht die Rückseite an der Sohle; "
                           "negativ, wo sich die Mauer an den Boden lehnt"))]
    return [
        hoehe,
        Feld("d_o", "d_o", M, T("Dicke der Wand oben"), 2, beschriftung=T("Wand oben"),
             schritt=0.05),
        Feld("d_u", "d_u", M, T("Dicke der Wand unten, an der Fussplatte"), 2,
             beschriftung=T("Wand unten"), schritt=0.05,
             hinweis=T("Die Rückseite ist lotrecht, die Vorderseite geneigt")),
        Feld("h_F", "h_F", M, T("Dicke der Fussplatte"), 2, beschriftung=T("Fussplatte"),
             schritt=0.05),
        Feld("l_V", "l_V", M, T("Länge der Fussplatte vor der Wand"), 2,
             beschriftung=T("Platte vorn"), schritt=0.1),
        Feld("l_H", "l_H", M, T("Länge der Fussplatte hinter der Wand"), 2,
             beschriftung=T("Platte hinten"), schritt=0.1,
             hinweis=T("Der Boden darauf hält die Mauer"))]


def _gelaende() -> List[Feld]:
    return [
        Feld("beta", r"\beta", GRAD, T("Neigung des Geländes hinter der Mauer"), 1,
             regeln.KAP_COULOMB, beschriftung=T("Neigung des Geländes"), schritt=5,
             hinweis=T("Steigt von der Oberkante der Mauer an nach hinten")),
        Feld("q_G", "q_G", KN_PRO_M2, T("Ständige Auflast auf dem Gelände"), 1, regeln.KAP_AUFLAST,
             beschriftung=T("Ständige Auflast"), schritt=5,
             hinweis=T("Gleichmässig und unbegrenzt, je m² Grundriss")),
        Feld("q_Q", "q_Q", KN_PRO_M2, T("Veränderliche Auflast auf dem Gelände"), 1,
             regeln.KAP_AUFLAST, beschriftung=T("Veränderliche Auflast"), schritt=5,
             hinweis=T("Gleichmässig und unbegrenzt, je m² Grundriss – etwa Verkehr")),
        Feld("t", "t", M, T("Tiefe der Sohle unter dem Gelände vorn"), 2,
             beschriftung=T("Tiefe der Sohle"), schritt=0.1,
             hinweis=T("Unter dem Gelände vor der Mauer, es liegt waagrecht"))]


def _grundwasser(grundwasser: Grundwasser) -> List[Feld]:
    if grundwasser is not Grundwasser.MIT:
        return []
    return [Feld("t_w", "t_w", M, T("Tiefe des Grundwasserspiegels hinter der Mauer"), 2,
                 beschriftung=T("Spiegel hinten"), schritt=0.5,
                 hinweis=T("Ab der Oberkante der Mauer nach unten")),
            Feld("t1", "t_1", M, T("Tiefe des Grundwasserspiegels vor der Mauer"), 2,
                 beschriftung=T("Spiegel vorn"), schritt=0.1,
                 hinweis=T("Ab dem Gelände vorn nach unten"))]


def _kopf() -> List[Feld]:
    return [
        Feld("N_G", "N_G", KN_PRO_M, T("Ständige Normalkraft am Kopf der Mauer"), 1,
             beschriftung=T("Normalkraft, ständig"), schritt=5, leer=0.0,
             hinweis=T("Drückt nach unten, in der Mitte der Wand")),
        Feld("H_G", "H_G", KN_PRO_M, T("Ständige waagrechte Kraft am Kopf der Mauer"), 1,
             beschriftung=T("Waagrecht, ständig"), schritt=1, leer=0.0,
             hinweis=T("Schiebt die Mauer nach vorn")),
        Feld("M_G", "M_G", KNM_PRO_M, T("Ständiges Moment am Kopf der Mauer"), 1,
             beschriftung=T("Moment, ständig"), schritt=1, leer=0.0,
             hinweis=T("Kippt die Mauer nach vorn")),
        Feld("N_Q", "N_Q", KN_PRO_M, T("Veränderliche Normalkraft am Kopf der Mauer"), 1,
             beschriftung=T("Normalkraft, veränderlich"), schritt=5, leer=0.0,
             hinweis=T("Drückt nach unten, in der Mitte der Wand")),
        Feld("H_Q", "H_Q", KN_PRO_M, T("Veränderliche waagrechte Kraft am Kopf der Mauer"), 1,
             beschriftung=T("Waagrecht, veränderlich"), schritt=1, leer=0.0,
             hinweis=T("Schiebt die Mauer nach vorn, etwa der Wind auf eine Wand darüber")),
        Feld("M_Q", "M_Q", KNM_PRO_M, T("Veränderliches Moment am Kopf der Mauer"), 1,
             beschriftung=T("Moment, veränderlich"), schritt=1, leer=0.0,
             hinweis=T("Kippt die Mauer nach vorn, etwa der Holm eines Geländers"))]


def _erddruck(druck: Mauerdruck, druck_gebrauch: Mauerdruck) -> List[Feld]:
    if Mauerdruck.ERHOEHT not in (druck, druck_gebrauch):
        return []
    return [Feld("mu", r"\mu", EINHEITSLOS,
                 T("Anteil des Ruhedrucks am erhöhten aktiven Erddruck"), 2,
                 beschriftung=T("Anteil des Ruhedrucks"), schritt=0.1,
                 hinweis=T("e = e_a + μ · (e_0 − e_a): 0 ist der aktive Erddruck, 1 der Ruhedruck "
                           "– die Norm nennt keine Zahl"))]


def _bewehrung(bauart: Bauart) -> List[Feld]:
    if bauart is Bauart.GEWICHT:
        return []
    felder = [Feld("c_W", "c_W", MM, T("Überdeckung der Wand, vorn und hinten"), 0,
                   beschriftung=T("Überdeckung der Wand"), schritt=5, hilfe=ueberdeckung.HILFE),
              Feld("c_o", "c_o", MM, T("Überdeckung der Fussplatte oben"), 0,
                   beschriftung=T("Überdeckung oben"), schritt=5, hilfe=ueberdeckung.HILFE),
              Feld("c_u", "c_u", MM, T("Überdeckung der Fussplatte unten"), 0,
                   beschriftung=T("Überdeckung unten"), schritt=5, hilfe=ueberdeckung.HILFE)]
    for lage, durchmesser, teilung, phi, s in (
            (Lage.WAND_HINTEN, T("Durchmesser der Bewehrung in der Wand hinten"),
             T("Teilung der Bewehrung in der Wand hinten"), T("Ø Wand hinten"),
             T("Teilung Wand hinten")),
            (Lage.WAND_VORN, T("Durchmesser der Bewehrung in der Wand vorn"),
             T("Teilung der Bewehrung in der Wand vorn"), T("Ø Wand vorn"),
             T("Teilung Wand vorn")),
            (Lage.PLATTE_OBEN, T("Durchmesser der Bewehrung in der Fussplatte oben"),
             T("Teilung der Bewehrung in der Fussplatte oben"), T("Ø Platte oben"),
             T("Teilung Platte oben")),
            (Lage.PLATTE_UNTEN, T("Durchmesser der Bewehrung in der Fussplatte unten"),
             T("Teilung der Bewehrung in der Fussplatte unten"), T("Ø Platte unten"),
             T("Teilung Platte unten"))):
        felder += [Feld(f"phi_{lage.value}", rf"\varnothing_{{{lage.index}}}", MM, durchmesser, 0,
                        beschriftung=phi, schritt=2),
                   Feld(f"s_{lage.value}", f"s_{{{lage.index}}}", MM, teilung, 0,
                        beschriftung=s, schritt=10)]
    return [*felder,
            Feld("phi_l", r"\varnothing_l", MM, T("Durchmesser der Längseisen"), 0,
                 beschriftung=T("Ø längs"), schritt=2,
                 hinweis=T("In Wand und Fussplatte, auf jeder Seite")),
            Feld("s_l", "s_l", MM, T("Teilung der Längseisen"), 0, beschriftung=T("Teilung längs"),
                 schritt=10)]


def _baugrund(bauart: Bauart) -> List[Feld]:
    if bauart is Bauart.GEWICHT:
        return []
    return [Feld("M_E", "M_E", MN_PRO_M2, T("Zusammendrückungsmodul des Baugrunds"), 0,
                 "Kap. 11.3", beschriftung=T("Zusammendrückungsmodul"), schritt=5,
                 hinweis=T("für die Steifigkeit des Fundaments gegenüber dem Boden"))]


def _beiwerte(bauart: Bauart, grundwasser: Grundwasser, erdwiderstand: bool) -> List[Feld]:
    felder = [
        Feld("gamma_G_sup", r"\gamma_{G,sup}", EINHEITSLOS,
             T("Lastbeiwert des Gewichts, ungünstig"), 2, SIA_LASTBEIWERTE,
             beschriftung=T("γ_G,sup"), schritt=0.05,
             hinweis=T("Auch für die ständige Kraft und das ständige Moment am Kopf")),
        Feld("gamma_G_inf", r"\gamma_{G,inf}", EINHEITSLOS,
             T("Lastbeiwert des Gewichts, günstig, für Grundbruch und Gleiten"), 2,
             REFERENZ_GAMMA_INF, beschriftung=T("γ_G,inf"), schritt=0.05),
        Feld("gamma_G_kipp", r"\gamma_{G,inf,1}", EINHEITSLOS,
             T("Lastbeiwert des Gewichts, günstig, für das Kippen"), 2, REFERENZ_GAMMA_KIPPEN,
             beschriftung=T("γ_G,inf Kippen"), schritt=0.05, hinweis=T("Grenzzustand Typ 1")),
        Feld("gamma_Q", r"\gamma_Q", EINHEITSLOS,
             T("Lastbeiwert der veränderlichen Lasten ausser dem Erddruck"), 2,
             SIA_LASTBEIWERTE, beschriftung=T("γ_Q"), schritt=0.05),
        Feld("gamma_GQ", r"\gamma_{G,Q}", EINHEITSLOS,
             T("Lastbeiwert des Erddrucks aus Boden und Auflast"), 2, SIA_LASTBEIWERTE,
             beschriftung=T("Lastbeiwert des Erddrucks"), schritt=0.05,
             hinweis=T("Auch für den Teil aus der veränderlichen Auflast"))]
    if grundwasser is Grundwasser.MIT:
        felder += [
            Feld("gamma_W", r"\gamma_W", EINHEITSLOS, T("Lastbeiwert des Wasserdrucks"), 2,
                 REFERENZ_WASSER, beschriftung=T("Lastbeiwert des Wassers"), schritt=0.05,
                 hinweis=T("Grenzzustand Typ 2, hinten und vorn derselbe")),
            Feld("gamma_W_inf", r"\gamma_{W,inf}", EINHEITSLOS,
                 T("Lastbeiwert des Auftriebs, günstig"), 2, SIA_LASTBEIWERTE,
                 beschriftung=T("Auftrieb, günstig"), schritt=0.05,
                 hinweis=T("Wo das Gewicht ungünstig wirkt")),
            Feld("gamma_W_kipp", r"\gamma_{W,1}", EINHEITSLOS,
                 T("Lastbeiwert des Wassers für das Kippen"), 2, SIA_LASTBEIWERTE,
                 beschriftung=T("Wasser beim Kippen"), schritt=0.05,
                 hinweis=T("Grenzzustand Typ 1"))]
    if erdwiderstand:
        felder.append(Feld("gamma_M", r"\gamma_M", EINHEITSLOS,
                           T("Widerstandsbeiwert des Erdwiderstands"), 2, regeln.SIA_WIDERSTAND,
                           beschriftung=T("Widerstandsbeiwert"), schritt=0.05,
                           hinweis=T("R_d = R_k / γ_M")))
    felder.append(Feld("psi", r"\psi", EINHEITSLOS,
                       T("Anteil der veränderlichen Lasten im Gebrauch"), 2,
                       beschriftung=T("ψ im Gebrauch"), schritt=0.1,
                       hinweis=T("1.0 ist der volle Wert, auf der sicheren Seite")))
    if bauart is Bauart.WINKEL:
        felder.append(Feld("D_max", "D_{max}", MM, T("Grösstkorn"), 0,
                           beschriftung=T("Grösstkorn"), schritt=1))
    return felder


#: M_E des Bodens unter der Sohle, für die Steifigkeit der Fussplatte -- er kommt aus dem
#: Boden, nicht aus einem Feld, und steht darum für sich.
BAUGRUND = Gruppe(T("Baugrund"), _baugrund, nach=("bauart",))

#: Die Zahlen einer Stützmauer, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
VORGABEN = (
    Gruppe(T("Form"), _form, nach=("bauart",)),
    Gruppe(T("Gelände und Auflast"), _gelaende),
    Gruppe(T("Grundwasser"), _grundwasser, nach=("grundwasser",)),
    Gruppe(T("Last am Kopf"), _kopf),
    Gruppe(T("Erddruck"), _erddruck, nach=("druck", "druck_gebrauch")),
    Gruppe(T("Bewehrung"), _bewehrung, nach=("bauart",)),
    Gruppe(T("Beiwerte"), _beiwerte, nach=("bauart", "grundwasser", "erdwiderstand"),
           stellungen=(("erdwiderstand", (False, True)),)),
)


# ===========================================================================
# Das Bauteil
# ===========================================================================


class Stuetzmauer(Rechenobjekt):
    """
    Eine Stützmauer mit ihrem Boden, fertig für das Rechenwerk -- ``stahl``
    nur, wo ihre ``bauart`` bewehrt ist. ``vorgaben`` je Feld der :data:`VORGABEN` seine Zahl, wie sie eingegeben
    ist; ``unter_der_sohle`` der Boden, der die Sohle trägt, ``verhalten``,
    womit er trägt.
    """

    WAS = T("Stützmauer")

    def __init__(self, *, name: str, kennung: str, praefix: str, bauart: Bauart,
                 beton: Baustoff, stahl: Optional[Baustoff], fuge: Fugenflaeche,
                 schichten: Sequence[Bodenschicht], unter_der_sohle: Baustoff,
                 verhalten: Verhalten, wasser: Baustoff, grundwasser: Grundwasser,
                 druck: Mauerdruck, druck_gebrauch: Mauerdruck, erdwiderstand: bool,
                 laengs: Laengslage, rissanforderung: Rissanforderung,
                 vorgaben: Mapping[str, Groesse]) -> None:
        super().__init__(name, kennung, praefix)
        self.bauart, self.beton, self.stahl = bauart, beton, stahl
        self.fuge, self.schichten = fuge, list(schichten)
        self.laengs, self.rissanforderung = laengs, rissanforderung
        self.unter_der_sohle, self.verhalten = unter_der_sohle, verhalten
        self.wasser, self.grundwasser = wasser, grundwasser
        self.druck, self.druck_gebrauch = druck, druck_gebrauch
        self.erdwiderstand = erdwiderstand
        abschnitt = self.abschnitt
        for gruppe in VORGABEN:
            for f in gruppe.fuer(self):
                self.anmelden(f.kurz, *f.vorgabe(self.id, abschnitt, gruppe.titel,
                                                 vorgaben[f.kurz]))
        for i, s in enumerate(self.schichten, start=1):
            kasten = T("Schicht {nummer}: {name}", nummer=i, name=s.name)
            for gruppe in JE_SCHICHT:
                for f in gruppe.fuer(s):
                    d, vorgabe = f.nummeriert(i).vorgabe(self.id, abschnitt, kasten,
                                                         getattr(s, f.kurz))
                    self.anmelden(d.kurzname, d, vorgabe)
            for f in aus_dem_boden(s.verhalten):
                wert = Bodenwert(f.nummeriert(i), self.id, abschnitt, kasten, s.boden, f.kurz)
                self.anmelden(wert.ausgabe.kurzname, wert.ausgabe, wert)
        for f in BAUGRUND.fuer(self):
            wert = Bodenwert(f, self.id, abschnitt, BAUGRUND.titel, unter_der_sohle)
            self.anmelden(f.kurz, wert.ausgabe, wert)
        if grundwasser is Grundwasser.MIT:
            self.anmelden("gamma_w", *raumlast(self.id, abschnitt, wasser))
        self.anmelden("g", *erdbeschleunigung(self.id, abschnitt))
        self.rechnung = Bauteilprozedur(
            lambda e, p: Ausfuehrung({}, befund=self.rechnen_und_schreiben(e, p)),
            id=f"{self.id}.rechnung", ausgaben=[], bezuege=self.bezuege(), titel=self.WAS,
            abschnitt=abschnitt)
        """Die Prozedur, die die Mauer rechnet -- ihr Befund ist der des Kerns."""
        self.berechnungen.append(self.rechnung)

    @property
    def baustoffe(self) -> Sequence[Baustoff]:
        stoffe = {id(s): s for s in (self.beton, self.stahl, *(s.boden for s in self.schichten),
                                     self.unter_der_sohle, self.wasser) if s is not None}
        return tuple(stoffe.values())

    @property
    def abschnitt(self) -> Abschnitt:
        return Abschnitt(T("{was}: {name}", was=self.WAS, name=self.name), self.id, thema=THEMA)

    def bezuege(self) -> List[Eingabebezug]:
        """Was die Rechnung und die Nachweise lesen: alle Vorgaben und die Kennwerte von Beton und Stahl."""
        return [*(Eingabebezug(k, d.id) for k, d in self.definitionen.items()),
                *(Eingabebezug(k, self.beton.id_von(k)) for k in BETON[self.bauart]),
                *(Eingabebezug(k, self.stahl.id_von(k)) for k in STAHL[self.bauart])]

    def mauer(self, e: Eingaben) -> Mauer:
        """Die Mauer des Kerns, aus den Zahlen des Rechenwerks -- mit Überschreibungen."""
        def zahl(kurz: str, einheit: Einheit = EINHEITSLOS) -> float:
            return e.g(kurz).in_einheit(einheit)

        def alle(namen: Sequence[Tuple[str, Einheit]]) -> dict:
            """Was gerade eine Vorgabe ist -- sonst gilt die des Kerns."""
            return {n: zahl(n, einheit) for n, einheit in namen if e.hat(n)}

        schichten = tuple(
            Schicht(name=s.name, dicke=zahl(f"d_{i}", M), gamma=zahl(f"gamma_{i}", KN_PRO_M3),
                    gamma_g=zahl(f"gamma_g_{i}", KN_PRO_M3), verhalten=s.verhalten,
                    boden=s.boden.name,
                    **{f.kurz: zahl(f"{f.kurz}_{i}", f.einheit) for f in festigkeit(s.verhalten)})
            for i, s in enumerate(self.schichten, start=1))
        wasser = (Wasserstand(zahl("t_w", M), zahl("t1", M), zahl("gamma_w", KN_PRO_M3))
                  if self.grundwasser is Grundwasser.MIT else None)
        return Mauer(
            form=FORM[self.bauart](**alle([(f.kurz, M) for f in _form(self.bauart)])),
            t=zahl("t", M), schichten=schichten,
            gamma_beton=e.g(DICHTE[self.bauart]).si * e.g("g").si / 1e3, beta=zahl("beta", GRAD),
            q_G=zahl("q_G", KN_PRO_M2), q_Q=zahl("q_Q", KN_PRO_M2),
            kopf=Kopflast(**alle([(n, KNM_PRO_M if n[0] == "M" else KN_PRO_M)
                                  for n in ("N_G", "H_G", "M_G", "N_Q", "H_Q", "M_Q")])),
            wasser=wasser, druck=self.druck, druck_gebrauch=self.druck_gebrauch,
            erdwiderstand=self.erdwiderstand,
            sohle_undrainiert=self.verhalten is Verhalten.UNDRAINIERT,
            beiwerte=Beiwerte(**alle([(n, EINHEITSLOS) for n in Beiwerte.__dataclass_fields__])),
            **alle([("mu", EINHEITSLOS)]))

    def bewehrung(self, e: Eingaben) -> Bewehrung:
        def je_lage(feld: str) -> dict:
            return {lage: e.g(f"{feld}_{lage.value}").si for lage in Lage}

        return Bewehrung(phi=je_lage("phi"), s=je_lage("s"),
                         c={lage: e.g(lage.ueberdeckung).si for lage in Lage},
                         phi_l=e.g("phi_l").si, s_l=e.g("s_l").si, laengs=self.laengs)

    def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Befund:
        """
        Die Mauer gerechnet und aufgeschrieben: dazu, was in ihrem Beton wirkt,
        in Wand und Fussplatte oder in ihren Fugen, und die Steifigkeit der
        Fussplatte gegenüber dem Boden.
        """
        from opencivil.stuetzmauer import herleitung

        mauer = self.mauer(e)
        if self.bauart is Bauart.GEWICHT:
            befund = rechne(mauer)
            if befund.bereit:
                befund.fugen = fugen(mauer)
        else:
            bewehrung = self.bewehrung(e)
            befund = rechne(mauer, bewehrung.pruefen(mauer.form))
            if befund.bereit:
                befund.beton = schnitte.beton(befund, bewehrung)
                befund.K = steifigkeit(E=e.g("E_cm").si, M_E=e.g("M_E").si, d=e.g("h_F").si,
                                       l=mauer.form.B)
        herleitung.schreiben(self, befund, e, p)
        return befund
