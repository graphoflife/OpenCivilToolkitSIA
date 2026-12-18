"""
opencivil/erddruck/wand.py -- der Erddruck auf eine Wand, als Zahlen.

VERANTWORTUNG:
Eine Wand mit dem Boden dahinter (:class:`Wand`, :class:`Schicht`) und was
auf sie drückt (:func:`rechne`): je Schicht die Beiwerte und die Neigung
der Gleitfläche (:class:`Schichtwerte`), über die Tiefe der Erddruck
waagrecht und lotrecht und der Wasserdruck, stückweise linear
(:class:`Strecke`), die Resultierenden je Ursache mit ihrem Angriffspunkt,
charakteristisch und als Bemessungswert (:class:`Kraefte`), und die Ecken
des Gleitkeils für ein Bild (:class:`Gleitkeil`). Was nicht stimmt oder
fehlt, sagt :func:`pruefen`. Die Regeln stehen in
:mod:`opencivil.geotechnik.erddruck`, die Herleitung in
:mod:`opencivil.erddruck.herleitung`.

DIE WAND IM SCHNITT:
Je Meter Wand. z zählt ab dem Kopf der Wand lotrecht nach unten bis zu
ihrem Fuss in der Tiefe H. Die Schichten liegen vom Kopf an untereinander,
ihre Grenzen waagrecht -- nach Vorgabe, nicht nachgeschlagen, wo das
Gelände geneigt ist; das Gelände beginnt am Kopf und steigt unter β. Eine
Auflast q liegt unbegrenzt und gleichmässig auf ihm, je Fläche im
Grundriss, ständig und veränderlich je für sich. Ein Grundwasserspiegel
hinter der Wand in der Tiefe t_w, darunter steht das Wasser hydrostatisch.

DIE ARTEN:
aktiv und passiv nach Coulomb (Kap. 9.3.13), je Schicht mit ihrem φ'_k und
der Last der Schichten darüber (Kap. 9.3.16): an einer Grenze springt der
Erddruck mit dem Beiwert. Der Ruhedruck mit K_0 (SIA 261:2020, Gl. (5)),
ohne Kohäsion; an einer geneigten Wand wirkt er wie an einer lotrechten
unter δ = β zur Normalen der Wand -- nach Vorgabe, nicht nachgeschlagen.
Erhöht aktiv: e = e_a + μ · (e_0 − e_a), je Komponente; μ = 0.5 nach
Vorgabe, nicht nachgeschlagen.

DIE ZUGZONE (SIA 261:2020, 4.3.2.2):
Wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückte, gilt
nach Wahl (:class:`Zugzone`) mindestens 5 kN/m² -- so weit der Rechenwert
darunter liegt, also ohne Sprung --, oder der Erddruck ohne Kohäsion bis
zur Tiefe, in der der Rechenwert null wird; dort springt er auf null.
Undrainiert gilt dasselbe mit s_u -- nach Vorgabe, nicht nachgeschlagen.

DIE URSACHEN:
«Boden» ist der Erddruck aus dem Boden und der ständigen Auflast;
«Auflast», was die veränderliche dazugibt: der Erddruck mit beiden weniger
dem mit der ständigen allein -- eine Zugzone zählt so, wie sie mit beiden
liegt. «Wasser» ist der Wasserdruck der drainierten Schichten; in einer
undrainierten steckt das Wasser in der totalen Spannung.

DIE BEMESSUNG:
Erddruck aus Boden und Auflast mit γ_G,Q, Wasserdruck mit γ_W (SIA
260:2013, Tabelle 1, Typ 2), jede Kraft mit allen Komponenten
(SIA 267:2013, 5.4.1.2). Der Erdwiderstand ist ein Widerstand: R_d = R_k /
γ_M (SIA 267:2013, Gl. (13), (14)) -- ohne die veränderliche Auflast, die
günstig wirkt und nicht immer liegt.

VORZEICHEN:
e_h drückt gegen die Wand; e_v ist positiv, wo der Boden die Wand nach
unten zieht. Der Wasserdruck wirkt normal zur Wand: w waagrecht, −w · tan α
lotrecht. Der Gleitkeil hat x waagrecht ab dem Kopf der Wand in den Boden
hinein und z ab dem Kopf nach unten.

EINHEITEN:
Längen in m, Winkel in Grad, Raumlasten in kN/m³, Spannungen in kN/m²,
Kräfte in kN/m -- blanke Zahlen, wie in der Maske.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Callable, Iterator, List, Optional, Sequence, Tuple

from opencivil.core.sprache import T, normstelle
from opencivil.core.wahl import Wahl
from opencivil.geotechnik import erddruck as regeln
from opencivil.geotechnik.profil import Profil
from opencivil.geotechnik.verhalten import Verhalten, fehlende_festigkeit
from opencivil.stabwerk.system import Meldung

#: Die Raumlast des Wassers in kN/m³ -- mit g = 10 m/s², wie das Eigengewicht im Projekt.
GAMMA_W = 10.0

#: Der Lastbeiwert des ungünstig wirkenden Erddrucks, auch aus veränderlicher
#: Auflast, γ_G,Q,sup für den Grenzzustand Typ 2 (SIA 260:2013, Tabelle 1).
GAMMA_ERDDRUCK = 1.35

#: Der Lastbeiwert des ungünstig wirkenden Wasserdrucks, Typ 2 (SIA 260:2013, Tabelle 1).
GAMMA_WASSER = 1.20

#: Wo der erhöhte aktive Erddruck zwischen aktivem Erddruck und Ruhedruck liegt
#: -- nach Vorgabe, nicht nachgeschlagen: die Norm nennt keine Zahl.
MU = 0.5

SIA_LASTBEIWERTE = normstelle("SIA 260:2013, Tabelle 1")
SIA_KOMPONENTEN = normstelle("SIA 267:2013, 5.4.1.2")
SIA_ARTEN = normstelle("SIA 261:2020, 4.3.1, Tabelle 1")

#: Was gilt, solange es keine Schicht gibt.
KEINE_SCHICHT = T("Noch keine Schicht – die Schichten hinter der Wand von oben nach unten "
                  "eingeben.")

#: Wie nah zwei Tiefen beieinander liegen dürfen, um als dieselbe zu gelten, in m.
_TOLERANZ = 1e-9


# ===========================================================================
# Die Wahlen
# ===========================================================================


class Erddruckart(Wahl):
    """Wie weit die Wand nachgibt -- und damit, welcher Erddruck auf sie wirkt (SIA 261:2020, Tabelle 1)."""

    AKTIV = "aktiv"
    ERHOEHT = "erhoeht"
    RUHE = "ruhe"
    PASSIV = "passiv"

    @property
    def beschriftung(self) -> str:
        return {Erddruckart.AKTIV: T("aktiv"), Erddruckart.ERHOEHT: T("erhöht aktiv"),
                Erddruckart.RUHE: T("in Ruhe"), Erddruckart.PASSIV: T("passiv")}[self]

    @property
    def erklaerung(self) -> str:
        return {Erddruckart.AKTIV: T("Die Wand gibt nach, bis der Boden hinter ihr gleitet"),
                Erddruckart.ERHOEHT: T("Die Wand gibt nur beschränkt nach: zwischen aktivem "
                                       "Erddruck und Ruhedruck"),
                Erddruckart.RUHE: T("Die Wand gibt nicht nach, der Boden bleibt in Ruhe"),
                Erddruckart.PASSIV: T("Die Wand drückt in den Boden, bis er vor ihr gleitet: der "
                                      "Erdwiderstand")}[self]

    @property
    def mit_aktivem(self) -> bool:
        """Ob der aktive Erddruck eingeht -- aktiv und erhöht aktiv."""
        return self in (Erddruckart.AKTIV, Erddruckart.ERHOEHT)

    @property
    def mit_ruhedruck(self) -> bool:
        """Ob der Ruhedruck eingeht -- Ruhedruck und erhöht aktiv."""
        return self in (Erddruckart.RUHE, Erddruckart.ERHOEHT)


class Wandreibung(Wahl):
    """Ob die Wand Reibung aufnimmt (SIA 267:2013, 12.4.2.2)."""

    RAU = "rau"
    GLATT = "glatt"

    @property
    def beschriftung(self) -> str:
        return {Wandreibung.RAU: T("rau"), Wandreibung.GLATT: T("glatt")}[self]

    @property
    def erklaerung(self) -> str:
        return {Wandreibung.RAU: T("δ = 2/3 · φ'_k aktiv, δ = β beim Ruhedruck, δ = −φ'_k / 2 "
                                   "passiv ({stelle})", stelle=regeln.SIA_WANDREIBUNG),
                Wandreibung.GLATT: T("δ = 0: eine glatte Wand, etwa beschichtet, oder kaum "
                                     "Verschiebung zwischen Wand und Boden ({stelle})",
                                     stelle=normstelle("SIA 261:2020, 4.3.2.3; SIA 267:2013, "
                                                       "12.4.2.2"))}[self]


class Zugzone(Wahl):
    """Was gilt, wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückt (SIA 261:2020, 4.3.2.2)."""

    MINDESTDRUCK = "mindestdruck"
    OHNE_KOHAESION = "ohne_kohaesion"

    @property
    def beschriftung(self) -> str:
        return {Zugzone.MINDESTDRUCK: T("mindestens 5 kN/m²"),
                Zugzone.OHNE_KOHAESION: T("c' = 0 bis zur Tiefe, wo der Rechenwert null "
                                          "wird")}[self]

    @property
    def erklaerung(self) -> str:
        return {Zugzone.MINDESTDRUCK: T("Wo der Erddruck mit Kohäsion unter 5 kN/m² läge, gilt 5 "
                                        "kN/m²"),
                Zugzone.OHNE_KOHAESION: T("Wo der Erddruck mit Kohäsion unter null läge, gilt er "
                                          "ohne Kohäsion; darunter springt er auf den "
                                          "Rechenwert")}[self]


# ===========================================================================
# Die Wand
# ===========================================================================


@dataclass(frozen=True)
class Schicht:
    """
    Eine Schicht hinter der Wand -- welche Festigkeit gilt, sagt ihr
    :attr:`verhalten`. Ihre Zahlen sind die ihres Bodens, eines Materials
    (:attr:`boden`); was ihm fehlt, nennt ihn.
    """

    name: str
    dicke: float
    """In m."""

    gamma: float
    """Raumlast über dem Grundwasser, feucht, in kN/m³."""

    gamma_g: float
    """Raumlast unter dem Grundwasser, gesättigt, in kN/m³ (Kap. 1.4)."""

    verhalten: Verhalten = Verhalten.DRAINIERT
    phi_k: float = 0.0
    """Reibungswinkel, charakteristisch, in Grad -- drainiert."""

    c_k: float = 0.0
    """Kohäsion, charakteristisch, in kN/m² -- drainiert."""

    s_u: float = 0.0
    """Undrainierte Scherfestigkeit, charakteristisch, in kN/m² -- undrainiert."""

    boden: str = ""
    """Wie ihr Boden heisst -- ohne Namen heisst er wie die Schicht."""

    @property
    def undrainiert(self) -> bool:
        return self.verhalten is Verhalten.UNDRAINIERT

    @property
    def phi(self) -> float:
        """Der Reibungswinkel, mit dem sie rechnet, in rad: undrainiert null."""
        return 0.0 if self.undrainiert else math.radians(self.phi_k)

    @property
    def c(self) -> float:
        """Die Kohäsion, mit der sie rechnet: c'_k drainiert, s_u,k undrainiert."""
        return self.s_u if self.undrainiert else self.c_k


@dataclass(frozen=True)
class Wand:
    """Eine Wand mit dem Boden dahinter, wie sie gerechnet wird -- die Felder siehe Dateikopf."""

    hoehe: float
    """H, vom Kopf bis zum Fuss, lotrecht, in m."""

    schichten: Tuple[Schicht, ...]
    """Von oben nach unten; die unterste reicht mindestens bis zum Fuss der Wand."""

    art: Erddruckart = Erddruckart.AKTIV
    alpha: float = 0.0
    """Neigung der Wand gegen die Lotrechte, in Grad, positiv, wo ihr Kopf über den Boden hängt."""

    beta: float = 0.0
    """Neigung des Geländes, in Grad, positiv, wo es von der Wand weg steigt."""

    wandreibung: Wandreibung = Wandreibung.RAU
    zugzone: Zugzone = Zugzone.MINDESTDRUCK
    mu: float = MU
    """Erhöht aktiv: der Anteil des Wegs vom aktiven Erddruck zum Ruhedruck."""

    q_staendig: float = 0.0
    """Ständige Auflast auf dem Gelände, in kN/m²."""

    q_veraenderlich: float = 0.0
    """Veränderliche Auflast auf dem Gelände, in kN/m²."""

    grundwasser: Optional[float] = None
    """t_w, die Tiefe des Grundwasserspiegels ab dem Kopf der Wand, in m -- None ohne Grundwasser."""

    gamma_w: float = GAMMA_W
    gamma_erddruck: float = GAMMA_ERDDRUCK
    """γ_G,Q: der Lastbeiwert des Erddrucks aus Boden und Auflast."""

    gamma_wasser: float = GAMMA_WASSER
    """γ_W: der Lastbeiwert des Wasserdrucks."""

    gamma_m: float = regeln.GAMMA_M
    """γ_M: der Widerstandsbeiwert des Erdwiderstands."""

    @property
    def grenzen(self) -> List[Tuple[float, float]]:
        """Ober- und Unterkante jeder Schicht, ab dem Kopf der Wand."""
        heraus, oben = [], 0.0
        for schicht in self.schichten:
            heraus.append((oben, oben + schicht.dicke))
            oben += schicht.dicke
        return heraus


# ===========================================================================
# Was nicht stimmt
# ===========================================================================


def pruefen(wand: Wand) -> List[Meldung]:
    """
    Was an der Wand nicht stimmt -- rot, die Rechnung hält an -- oder fehlt
    -- grau, sie hält auch an --, dazu Hinweise. Die Grenzen nach Coulomb
    erst, wenn alle Zahlen in ihrem Bereich liegen.
    """
    meldungen: List[Meldung] = []

    def falsch(text: str, *elemente: str) -> None:
        meldungen.append(Meldung(text, tuple(elemente)))

    def fehlt(text: str, *elemente: str) -> None:
        meldungen.append(Meldung(text, tuple(elemente), fehler=False, unfertig=True))

    if wand.hoehe <= 0.0:
        falsch(T("Die Wand braucht eine Höhe über null."))
    if not wand.schichten:
        fehlt(KEINE_SCHICHT)
        return meldungen
    for schicht in wand.schichten:
        meldungen += _schicht_pruefen(schicht)
    tiefe = sum(s.dicke for s in wand.schichten)
    if wand.hoehe > 0.0 and tiefe < wand.hoehe - _TOLERANZ:
        fehlt(T("Die Schichten reichen bis {tiefe:g} m, die Wand bis {hoehe:g} m – eine Schicht "
                "ergänzen oder die unterste dicker machen.", tiefe=tiefe, hoehe=wand.hoehe))
    for wert, satz in ((wand.q_staendig, T("Die ständige Auflast kann nicht negativ sein.")),
                       (wand.q_veraenderlich, T("Die veränderliche Auflast kann nicht negativ "
                                                "sein."))):
        if wert < 0.0:
            falsch(satz)
    if wand.grundwasser is not None and wand.grundwasser < 0.0:
        falsch(T("Der Grundwasserspiegel liegt {hoehe:g} m über dem Kopf der Wand – höchstens "
                 "reicht er bis zum Kopf, t_w = 0.", hoehe=-wand.grundwasser))
    if wand.gamma_w <= 0.0:
        falsch(T("Das Wasser braucht eine Raumlast über null."))
    if not 0.0 <= wand.mu <= 1.0:
        falsch(T("μ = {mu:g} liegt nicht zwischen 0 und 1 – der erhöhte aktive Erddruck liegt "
                 "zwischen aktivem Erddruck und Ruhedruck.", mu=wand.mu))
    for wert, zeichen in ((wand.gamma_erddruck, "γ_G,Q"), (wand.gamma_wasser, "γ_W"),
                          (wand.gamma_m, "γ_M")):
        if wert <= 0.0:
            falsch(T("Der Beiwert {zeichen} muss über null liegen.", zeichen=zeichen))
    grund = regeln.grenze_wand(math.radians(wand.alpha), math.radians(wand.beta))
    if grund is not None:
        falsch(grund)
    meldungen += _wasser_pruefen(wand)
    if any(m.haelt_an for m in meldungen):
        return meldungen
    for schicht, (oben, _) in zip(wand.schichten, wand.grenzen):
        if oben < wand.hoehe - _TOLERANZ:
            meldungen += _grenzen_pruefen(wand, schicht)
    if any(m.haelt_an for m in meldungen):
        return meldungen
    return meldungen + _hinweise(wand)


def _schicht_pruefen(schicht: Schicht) -> List[Meldung]:
    """
    Was an den Zahlen einer Schicht nicht stimmt. Trägt ihr Boden mit ihrem
    Verhalten nicht (:func:`~opencivil.geotechnik.verhalten.fehlende_festigkeit`),
    ist das rot, wie bei Grundbruch und Pfahl: zu ändern ist, was dasteht,
    der Boden oder das Verhalten -- bis 2026-12-18 stand es grau, als die
    Schicht ihre Zahlen noch selbst trug.
    """
    heraus: List[Meldung] = []
    name = schicht.name
    if schicht.dicke <= 0.0:
        heraus.append(Meldung(T("Die Schicht {name} braucht eine Dicke über null.", name=name),
                              (name,)))
    if schicht.gamma <= 0.0 or schicht.gamma_g <= 0.0:
        heraus.append(Meldung(T("Die Schicht {name} braucht ihre Raumlasten γ und γ_g über "
                                "null.", name=name), (name,)))
    if not 0.0 <= schicht.phi_k < 90.0:
        heraus.append(Meldung(T("Die Schicht {name}: φ'_k = {phi:g}° liegt nicht zwischen 0° und "
                                "90°.", name=name, phi=schicht.phi_k), (name,)))
    if schicht.c_k < 0.0 or schicht.s_u < 0.0:
        heraus.append(Meldung(T("Die Schicht {name}: Kohäsion und Scherfestigkeit können nicht "
                                "negativ sein.", name=name), (name,)))
    fehlend = fehlende_festigkeit(schicht, schicht.boden or name)
    if fehlend is not None:
        heraus.append(Meldung(T("Die Schicht {name}: {grund}", name=name,
                                grund=T("{satz}.", satz=fehlend)), (name,)))
    return heraus


def _wasser_pruefen(wand: Wand) -> List[Meldung]:
    """Eine Schicht im Grundwasser, die gesättigt nicht schwerer ist als das Wasser: sie trüge nichts."""
    if wand.grundwasser is None:
        return []
    return [Meldung(T("Die Schicht {name} ist gesättigt mit γ_g = {gamma_g:g} kN/m³ nicht schwerer "
                      "als das Wasser mit γ_w = {gamma_w:g} kN/m³ – unter dem Grundwasserspiegel "
                      "trüge sie nichts.", name=s.name, gamma_g=s.gamma_g, gamma_w=wand.gamma_w),
                    (s.name,))
            for s, (oben, unten) in zip(wand.schichten, wand.grenzen)
            if max(oben, wand.grundwasser) < min(unten, wand.hoehe) - _TOLERANZ
            and s.gamma_g <= wand.gamma_w]


def _grenzen_pruefen(wand: Wand, schicht: Schicht) -> List[Meldung]:
    """Ob die Beiwerte der Schicht gelten, je nach Art (Coulomb, Ruhedruck) -- rot, wo nicht."""
    a, b = math.radians(wand.alpha), math.radians(wand.beta)
    if schicht.undrainiert and abs(wand.beta) > 1e-12:
        return [Meldung(T("Die Schicht {name} ist undrainiert: ohne Reibung gilt der Erddruck nur "
                          "bei waagrechtem Gelände ({kap}), hier ist β = {beta:.1f}°.",
                          name=schicht.name, kap=regeln.KAP_UNDRAINIERT, beta=wand.beta),
                        (schicht.name,))]
    gruende, phi = [], schicht.phi
    if wand.art.mit_aktivem:
        gruende.append(regeln.grenze_aktiv(phi, delta_aktiv(wand, schicht), a, b))
    if wand.art.mit_ruhedruck:
        gruende.append(regeln.grenze_ruhe(phi, b))
    if wand.art is Erddruckart.PASSIV:
        gruende.append(regeln.grenze_passiv(phi, delta_passiv(wand, schicht), a, b))
    return [Meldung(T("Die Schicht {name}: {grund}", name=schicht.name, grund=grund),
                    (schicht.name,))
            for grund in gruende if grund is not None]


def _hinweise(wand: Wand) -> List[Meldung]:
    """Was die Rechnung nicht hält, aber zu bedenken ist: steiles Gelände hinter einer Wand mit aktivem Erddruck."""
    oberste = wand.schichten[0]
    if (wand.art is Erddruckart.AKTIV and not oberste.undrainiert
            and wand.beta > oberste.phi_k / 2.0):
        return [Meldung(T("Das Gelände steigt mit β = {beta:.1f}° steiler an als φ'_k / 2 = "
                          "{halb:.1f}° der Schicht {name}: für so steiles Gelände nennt {stelle} "
                          "den erhöhten aktiven Erddruck oder den Ruhedruck.", beta=wand.beta,
                          halb=oberste.phi_k / 2.0, name=oberste.name,
                          stelle=normstelle("SIA 267:2013, 12.4.3.3")),
                        (oberste.name,), fehler=False)]
    return []


# ===========================================================================
# Die Beiwerte je Schicht
# ===========================================================================


def delta_aktiv(wand: Wand, schicht: Schicht) -> float:
    """Der Wandreibungswinkel des aktiven Erddrucks in rad -- an einer glatten Wand null."""
    return regeln.delta_aktiv(schicht.phi) if wand.wandreibung is Wandreibung.RAU else 0.0


def delta_ruhe(wand: Wand) -> float:
    """Der Wandreibungswinkel des Ruhedrucks in rad -- an einer glatten Wand null."""
    return regeln.delta_ruhe(math.radians(wand.beta)) if wand.wandreibung is Wandreibung.RAU else 0.0


def delta_passiv(wand: Wand, schicht: Schicht) -> float:
    """Der Wandreibungswinkel des Erdwiderstands in rad -- an einer glatten Wand null."""
    return regeln.delta_passiv(schicht.phi) if wand.wandreibung is Wandreibung.RAU else 0.0


@dataclass(frozen=True)
class Schichtwerte:
    """Was eine Schicht zum Erddruck beiträgt, so weit sie an der Wand liegt."""

    schicht: Schicht
    oben: float
    unten: float
    """Ober- und Unterkante an der Wand, in m ab ihrem Kopf -- unten höchstens der Fuss."""

    aktiv: Optional[regeln.Beiwert] = None
    """K_a mit Richtung -- aktiv und erhöht aktiv."""

    ruhe: Optional[regeln.Beiwert] = None
    """K_0 mit Richtung -- Ruhedruck und erhöht aktiv."""

    passiv: Optional[regeln.Beiwert] = None
    """K_p mit Richtung -- passiv."""

    auflastfaktor: float = 1.0
    """1 / (1 − tan α · tan β): was eine Auflast am Keil nach Coulomb mehr drückt."""

    gleitwinkel: Optional[float] = None
    """ϑ in Grad -- None beim Ruhedruck und wo der Keil keine Ecke hat."""

    @property
    def keil(self) -> Optional[regeln.Beiwert]:
        """Der Beiwert, dessen Keil gezeichnet wird: der aktive, sonst der passive."""
        return self.aktiv if self.aktiv is not None else self.passiv


def schichtwerte(wand: Wand) -> Tuple[Schichtwerte, ...]:
    """Je Schicht an der Wand ihre Beiwerte und ihr Gleitwinkel -- erst :func:`pruefen` fragen."""
    a, b = math.radians(wand.alpha), math.radians(wand.beta)
    heraus = []
    for schicht, (oben, unten) in zip(wand.schichten, wand.grenzen):
        if oben >= wand.hoehe - _TOLERANZ:
            break
        phi = schicht.phi
        werte = Schichtwerte(schicht, oben, min(unten, wand.hoehe),
                             auflastfaktor=regeln.auflastfaktor(a, b))
        if wand.art.mit_aktivem:
            d = delta_aktiv(wand, schicht)
            werte = replace(werte, aktiv=regeln.Beiwert(regeln.aktiv(phi, d, a, b), d, a))
        if wand.art.mit_ruhedruck:
            d = delta_ruhe(wand)
            werte = replace(werte, ruhe=regeln.Beiwert(regeln.ruhe(phi, b), d, a))
        if wand.art is Erddruckart.PASSIV:
            d = delta_passiv(wand, schicht)
            werte = replace(werte, passiv=regeln.Beiwert(regeln.passiv(phi, d, a, b), d, a))
        if werte.keil is not None:
            theta = regeln.gleitwinkel(phi, werte.keil.delta, a, b,
                                       aktiv=werte.aktiv is not None)
            werte = replace(werte, gleitwinkel=None if theta is None else math.degrees(theta))
        heraus.append(werte)
    return tuple(heraus)


# ===========================================================================
# Die Spannungen im Boden
# ===========================================================================


def profil(wand: Wand) -> Profil:
    """
    Der Boden hinter der Wand als Profil des Baugrunds, wie Pfahl und
    Böschung es rechnen (:class:`~opencivil.geotechnik.profil.Profil`): z ab
    dem Kopf der Wand, über dem Grundwasserspiegel γ, darunter γ_g, das
    Wasser hydrostatisch ab t_w. Ohne Grundwasser liegt sein Spiegel
    unendlich tief. Bis 2026-12-18 rechnete das hier eine eigene Funktion.
    """
    return Profil([s.dicke for s in wand.schichten], [s.gamma for s in wand.schichten],
                  math.inf if wand.grundwasser is None else wand.grundwasser, wand.gamma_w,
                  gesaettigt=[s.gamma_g for s in wand.schichten])


def spannungen(wand: Wand, z: float) -> Tuple[float, float, float]:
    """
    σ_v, u und σ'_v = σ_v − u in der Tiefe z ab dem Kopf der Wand, in kN/m²,
    ohne Auflast (:func:`profil`).
    """
    boden = profil(wand)
    return boden.sigma_v(z), boden.u(z), boden.sigma_v_wirksam(z)


# ===========================================================================
# Der Verlauf über die Tiefe
# ===========================================================================

#: Ein Wert an Ober- und Unterkante einer Strecke.
Paar = Tuple[float, float]


@dataclass(frozen=True)
class Strecke:
    """Ein Stück der Wand, auf dem sich alles linear ändert: je Wert an Ober- und Unterkante."""

    schicht: int
    """Welche Schicht der Wand, als Stelle in :attr:`Wand.schichten`."""

    oben: float
    unten: float
    sigma_v: Paar
    """Die totale lotrechte Spannung ohne Auflast, in kN/m²."""

    u: Paar
    """Der Porenwasserdruck, in kN/m²."""

    e_h: Paar
    """Erddruck waagrecht aus Boden und ständiger Auflast, in kN/m²."""

    e_v: Paar
    """Erddruck lotrecht aus Boden und ständiger Auflast, in kN/m², positiv nach unten."""

    e_h_q: Paar
    """Was die veränderliche Auflast waagrecht dazugibt, in kN/m²."""

    e_v_q: Paar
    """Was die veränderliche Auflast lotrecht dazugibt, in kN/m²."""

    w: Paar
    """Wasserdruck waagrecht, in kN/m² -- null in einer undrainierten Schicht."""

    @property
    def laenge(self) -> float:
        return self.unten - self.oben


def _gerade(z1: float, z2: float, a: float, b: float) -> Callable[[float], float]:
    """Die Gerade durch (z1, a) und (z2, b)."""
    if z2 - z1 <= _TOLERANZ:
        return lambda z: a
    return lambda z: a + (b - a) * (z - z1) / (z2 - z1)


def _stuecke(wand: Wand, werte: Sequence[Schichtwerte]) -> Iterator[Tuple[int, float, float]]:
    """Je Stück, auf dem sich die Spannungen linear ändern: Schicht, Ober- und Unterkante."""
    for i, sw in enumerate(werte):
        grenzen = [sw.oben, sw.unten]
        t_w = wand.grundwasser
        if t_w is not None and sw.oben + _TOLERANZ < t_w < sw.unten - _TOLERANZ:
            grenzen.insert(1, t_w)
        for oben, unten in zip(grenzen, grenzen[1:]):
            yield i, oben, unten


class _Erddruck:
    """
    Der Erddruck einer Schicht in der Tiefe z, mit der Auflast q auf dem
    Gelände: aktiv (nach der Zugzone), in Ruhe und passiv, waagrecht.
    """

    def __init__(self, wand: Wand, sw: Schichtwerte, sigma: Callable[[float], float]) -> None:
        self.wand, self.sw, self.sigma = wand, sw, sigma
        self.c = sw.schicht.c

    def aktiv_rechnerisch(self, z: float, q: float) -> float:
        K = self.sw.aktiv
        return (K.h * (self.sigma(z) + self.sw.auflastfaktor * q)
                - regeln.kohaesionsglied(self.c, K.h))

    def aktiv(self, z: float, q: float, zweig: str) -> float:
        """Der aktive Erddruck auf dem Zweig, den die Zugzone an dieser Stelle wählt (:meth:`zweig`)."""
        if zweig == "mindestens":
            return regeln.MINDESTDRUCK
        if zweig == "ohne_kohaesion":
            return self.sw.aktiv.h * (self.sigma(z) + self.sw.auflastfaktor * q)
        return self.aktiv_rechnerisch(z, q)

    def schwelle(self) -> Optional[float]:
        """Wo die Zugzone den Zweig wechselt -- None ohne Kohäsion oder ohne aktiven Erddruck."""
        if self.sw.aktiv is None or self.c <= 0.0:
            return None
        return regeln.MINDESTDRUCK if self.wand.zugzone is Zugzone.MINDESTDRUCK else 0.0

    def zweig(self, z: float, q: float) -> str:
        """Welcher Zweig in der Tiefe z gilt: der Rechenwert oder, darunter, was die Zugzone setzt."""
        schwelle = self.schwelle()
        if schwelle is None or self.aktiv_rechnerisch(z, q) >= schwelle:
            return "rechnerisch"
        return "mindestens" if self.wand.zugzone is Zugzone.MINDESTDRUCK else "ohne_kohaesion"

    def ruhe(self, z: float, q: float) -> float:
        return self.sw.ruhe.h * (self.sigma(z) + q)

    def passiv(self, z: float, q: float) -> float:
        K = self.sw.passiv
        return (K.h * (self.sigma(z) + self.sw.auflastfaktor * q)
                + regeln.kohaesionsglied(self.c, K.h))

    def komponenten(self, z: float, q: float, zweig: str) -> Tuple[float, float]:
        """e_h und e_v in der Tiefe z, für die Art der Wand."""
        art, sw = self.wand.art, self.sw
        if art is Erddruckart.PASSIV:
            e = self.passiv(z, q)
            return e, e * sw.passiv.neigung
        if art is Erddruckart.RUHE:
            e = self.ruhe(z, q)
            return e, e * sw.ruhe.neigung
        e_a = self.aktiv(z, q, zweig)
        if art is Erddruckart.AKTIV:
            return e_a, e_a * sw.aktiv.neigung
        e_0, mu = self.ruhe(z, q), self.wand.mu
        return (e_a + mu * (e_0 - e_a),
                e_a * sw.aktiv.neigung + mu * (e_0 * sw.ruhe.neigung - e_a * sw.aktiv.neigung))


def verlauf(wand: Wand, werte: Sequence[Schichtwerte]) -> Tuple[Strecke, ...]:
    """
    Erddruck und Wasserdruck über die Tiefe, stückweise linear: geteilt an
    den Schichtgrenzen, am Grundwasserspiegel und wo die Zugzone beginnt
    oder endet -- mit und ohne veränderliche Auflast je für sich.
    """
    q_g, q_gq = wand.q_staendig, wand.q_staendig + wand.q_veraenderlich
    boden = profil(wand)
    heraus = []
    for i, oben, unten in _stuecke(wand, werte):
        sw = werte[i]
        sv_o, u_o = boden.sigma_v(oben), boden.u(oben)
        sv_u, u_u = boden.sigma_v(unten), boden.u(unten)
        if sw.schicht.undrainiert:
            sigma = _gerade(oben, unten, sv_o, sv_u)
            w_o = w_u = 0.0
        else:
            sigma = _gerade(oben, unten, sv_o - u_o, sv_u - u_u)
            w_o, w_u = u_o, u_u
        druck = _Erddruck(wand, sw, sigma)
        teilung = [oben, unten]
        schwelle = druck.schwelle()
        if schwelle is not None:
            for q in (q_g, q_gq):
                a, b = druck.aktiv_rechnerisch(oben, q), druck.aktiv_rechnerisch(unten, q)
                if (a - schwelle) * (b - schwelle) < 0.0:
                    teilung.append(oben + (schwelle - a) * (unten - oben) / (b - a))
        teilung = sorted(set(teilung))
        wasser = _gerade(oben, unten, w_o, w_u)
        spannung_v = _gerade(oben, unten, sv_o, sv_u)
        wasserdruck = _gerade(oben, unten, u_o, u_u)
        for z1, z2 in zip(teilung, teilung[1:]):
            if z2 - z1 <= _TOLERANZ:
                continue
            mitte = 0.5 * (z1 + z2)
            g = [druck.komponenten(z, q_g, druck.zweig(mitte, q_g)) for z in (z1, z2)]
            gq = [druck.komponenten(z, q_gq, druck.zweig(mitte, q_gq)) for z in (z1, z2)]
            heraus.append(Strecke(
                schicht=i, oben=z1, unten=z2,
                sigma_v=(spannung_v(z1), spannung_v(z2)), u=(wasserdruck(z1), wasserdruck(z2)),
                e_h=(g[0][0], g[1][0]), e_v=(g[0][1], g[1][1]),
                e_h_q=(gq[0][0] - g[0][0], gq[1][0] - g[1][0]),
                e_v_q=(gq[0][1] - g[0][1], gq[1][1] - g[1][1]),
                w=(wasser(z1), wasser(z2))))
    return tuple(heraus)


# ===========================================================================
# Die Resultierenden
# ===========================================================================


@dataclass(frozen=True)
class Resultierende:
    """Eine Kraft auf die Wand, je Meter: waagrecht und lotrecht, mit der Tiefe ihrer Angriffspunkte."""

    h: float
    """Waagrecht, in kN/m, positiv gegen die Wand."""

    v: float
    """Lotrecht, in kN/m, positiv nach unten."""

    z_h: Optional[float]
    """Wo die waagrechte Kraft angreift, in m ab dem Kopf der Wand -- None ohne Kraft."""

    z_v: Optional[float]
    """Wo die lotrechte Kraft angreift, in m ab dem Kopf der Wand -- None ohne Kraft."""

    def mal(self, faktor: float) -> "Resultierende":
        """Mit einem Beiwert, alle Komponenten gleich (SIA 267:2013, 5.4.1.2)."""
        return replace(self, h=faktor * self.h, v=faktor * self.v)


#: Keine Kraft.
NULL = Resultierende(0.0, 0.0, None, None)


def _integral(strecken: Sequence[Strecke], werte: Callable[[Strecke], Paar]) -> Tuple[float, float]:
    """∫ e dz und ∫ e · z dz, genau für jede lineare Strecke."""
    kraft = moment = 0.0
    for s in strecken:
        a, b = werte(s)
        z1, z2 = s.oben, s.unten
        kraft += 0.5 * (z2 - z1) * (a + b)
        moment += (z2 - z1) * (a * (2.0 * z1 + z2) + b * (z1 + 2.0 * z2)) / 6.0
    return kraft, moment


def resultierende(strecken: Sequence[Strecke], waagrecht: Callable[[Strecke], Paar],
                  lotrecht: Callable[[Strecke], Paar]) -> Resultierende:
    """Die Resultierende zweier Verläufe, mit der Tiefe ihrer Angriffspunkte: z = ∫ e · z dz / ∫ e dz."""
    h, m_h = _integral(strecken, waagrecht)
    v, m_v = _integral(strecken, lotrecht)
    return Resultierende(h, v, m_h / h if abs(h) > 1e-12 else None,
                         m_v / v if abs(v) > 1e-12 else None)


def summe(kraefte: Sequence[Resultierende]) -> Resultierende:
    """Mehrere Kräfte zusammen, mit dem gemeinsamen Angriffspunkt."""
    h = sum(k.h for k in kraefte)
    v = sum(k.v for k in kraefte)
    m_h = sum(k.h * k.z_h for k in kraefte if k.z_h is not None)
    m_v = sum(k.v * k.z_v for k in kraefte if k.z_v is not None)
    return Resultierende(h, v, m_h / h if abs(h) > 1e-12 else None,
                         m_v / v if abs(v) > 1e-12 else None)


@dataclass(frozen=True)
class Kraefte:
    """Die Resultierenden je Ursache -- charakteristisch oder bemessen."""

    boden: Resultierende
    """Erddruck aus dem Boden und der ständigen Auflast -- passiv: der Erdwiderstand."""

    auflast: Optional[Resultierende]
    """Was die veränderliche Auflast dazugibt -- None, wo sie nicht zählt: im bemessenen Erdwiderstand."""

    wasser: Resultierende
    """Der Wasserdruck."""

    @property
    def erddruck(self) -> Resultierende:
        """Boden und Auflast zusammen."""
        return summe([self.boden] + ([self.auflast] if self.auflast is not None else []))

    @property
    def gesamt(self) -> Resultierende:
        """Alles zusammen: Erddruck und Wasser."""
        return summe([self.erddruck, self.wasser])


def je_ursache(strecken: Sequence[Strecke], alpha: float) -> Kraefte:
    """Die Resultierenden je Ursache, mit charakteristischen Werten; ``alpha`` in Grad."""
    neigung = -math.tan(math.radians(alpha))
    return Kraefte(
        boden=resultierende(strecken, lambda s: s.e_h, lambda s: s.e_v),
        auflast=resultierende(strecken, lambda s: s.e_h_q, lambda s: s.e_v_q),
        wasser=resultierende(strecken, lambda s: s.w,
                             lambda s: (neigung * s.w[0], neigung * s.w[1])))


def bemessen(k: Kraefte, wand: Wand) -> Kraefte:
    """
    Die Bemessungswerte: Erddruck mit γ_G,Q, Wasser mit γ_W; der
    Erdwiderstand durch γ_M, ohne veränderliche Auflast. Siehe Dateikopf.
    """
    wasser = k.wasser.mal(wand.gamma_wasser)
    if wand.art is Erddruckart.PASSIV:
        return Kraefte(k.boden.mal(1.0 / wand.gamma_m), None, wasser)
    return Kraefte(k.boden.mal(wand.gamma_erddruck), k.auflast.mal(wand.gamma_erddruck), wasser)


# ===========================================================================
# Der Gleitkeil
# ===========================================================================

#: Ein Punkt des Schnitts: x waagrecht ab dem Kopf der Wand in den Boden, z ab dem Kopf nach unten, in m.
Punkt = Tuple[float, float]


@dataclass(frozen=True)
class Gleitkeil:
    """Der Keil hinter der Wand, für ein Bild: Kopf und Fuss der Wand, je Schicht eine Ecke, zuletzt das Gelände."""

    ecken: Tuple[Punkt, ...]
    gestrichelt: bool
    """Ob er nur zeigt, wo der aktive Erddruck gleiten liesse -- erhöht aktiv."""


def gleitkeil(wand: Wand, werte: Sequence[Schichtwerte]) -> Optional[Gleitkeil]:
    """
    Der Keil mit ebener Gleitfläche je Schicht, vom Fuss der Wand nach oben:
    in jeder Schicht unter ihrem Gleitwinkel, bis zu ihrer Oberkante oder
    vorher zum Gelände -- die oberste bis zum Gelände. None beim Ruhedruck
    und wo eine Schicht keinen Gleitwinkel hat.
    """
    if wand.art is Erddruckart.RUHE or any(sw.gleitwinkel is None for sw in werte):
        return None
    tb = math.tan(math.radians(wand.beta))
    x, z = 0.0 - wand.hoehe * math.tan(math.radians(wand.alpha)), wand.hoehe
    ecken: List[Punkt] = [(0.0, 0.0), (x, z)]
    for nummer, sw in reversed(list(enumerate(werte))):
        theta = math.radians(sw.gleitwinkel)
        nenner = math.sin(theta) - math.cos(theta) * tb
        bis_gelaende = (z + x * tb) / nenner if nenner > 0.0 else math.inf
        bis_oben = math.inf
        if nummer > 0 and math.sin(theta) > 0.0:
            bis_oben = (z - sw.oben) / math.sin(theta)
        weg = min(bis_gelaende, bis_oben)
        if not math.isfinite(weg):
            return None
        x, z = x + weg * math.cos(theta), z - weg * math.sin(theta)
        ecken.append((x, z))
        if bis_gelaende <= bis_oben:
            break
    return Gleitkeil(tuple(ecken), gestrichelt=wand.art is Erddruckart.ERHOEHT)


# ===========================================================================
# Die Rechnung
# ===========================================================================


@dataclass(frozen=True)
class Befund:
    """Was die Rechnung fand -- ohne Resultierende, wo eine Meldung sie anhält."""

    wand: Wand
    meldungen: Tuple[Meldung, ...]
    schichten: Tuple[Schichtwerte, ...] = ()
    strecken: Tuple[Strecke, ...] = ()
    charakteristisch: Optional[Kraefte] = None
    bemessung: Optional[Kraefte] = None
    gleitkeil: Optional[Gleitkeil] = None

    @property
    def gerechnet(self) -> bool:
        return self.charakteristisch is not None


def rechne(wand: Wand) -> Befund:
    """Die Wand gerechnet -- siehe Dateikopf. Was sie anhält, steht in den Meldungen des Befunds."""
    meldungen = pruefen(wand)
    if any(m.haelt_an for m in meldungen):
        return Befund(wand, tuple(meldungen))
    werte = schichtwerte(wand)
    strecken = verlauf(wand, werte)
    k = je_ursache(strecken, wand.alpha)
    return Befund(wand, tuple(meldungen), werte, strecken, k, bemessen(k, wand),
                  gleitkeil(wand, werte))
