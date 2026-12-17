"""
opencivil/nachweis/qa_verbund_werte.py -- was Kennzahlen und Nachweise im Verbund teilen.

VERANTWORTUNG:
Die Kennzahlen (:mod:`opencivil.nachweis.qa_verbund_kennzahlen`) und die
Nachweise je Lastfall (:mod:`opencivil.nachweis.qa_verbund`) lesen dieselben
Festigkeiten und schreiben dieselben Tabellen; beides steht hier, je einmal:

* je Gruppe die Festigkeit gezogen und gedrueckt (:class:`Verbundwerte`) --
  fuer die Verbundstuetze auch charakteristisch und den Elastizitaetsmodul;
* die Tabelle dieser Festigkeiten mit ihrem Ansatz (:func:`festigkeiten`);
* die Tabelle der Bleche mit ihren Klassen (:func:`klassen`);
* ``β`` nach 5.1.2.2 mit ``x_p`` und ``h`` (:func:`beta`).

Die Blechverbunddecke (:mod:`opencivil.nachweis.qa_blechverbund`) liest
dieselben Festigkeiten: ihr Profilblech ist eine Gruppe wie ein Betonstahl.

DIE FESTIGKEITEN (SIA 264:2014, 4.1.3 und 5.1.2.1):
Baustahl ``f_y/γ_a`` gezogen und gedrueckt, je Dicke wie im Stahl
(:class:`~opencivil.nachweis.qa_stahl_werte.Stahlwerte`); ``γ_a`` ist
``γ_M1`` des Baustahls -- 4.1.5 nennt 1.05, wie SIA 263. Beton gedrueckt
``0.85 η_fc f_ck/γ_c`` mit ``η_fc = 1`` und ohne ``η_t``, also nicht ``f_cd``
der SIA 262; gezogen nichts (4.3.2.1). Betonstahl ``f_sd`` seines Materials,
gedrueckt mit dem Wert fuer Druck. Profilblech ``f_yp/γ_ap`` (4.1.3, (1)),
nur gezogen: gedrueckt beult das duenne Blech, und das Werkzeug rechnet es
dort nicht (nach Vorgabe, nicht nachgeschlagen).

BEMESSUNG ODER CHARAKTERISTISCH:
Wie beim Stahl je Material der Wertesatz, den die Tragsicherheit waehlt:
charakteristisch ohne ``γ``, der Beton dann mit ``0.85 f_ck``. Die
Widerstaende heissen in beiden Faellen ``Rd`` (nach Vorgabe, nicht
nachgeschlagen).
"""

from __future__ import annotations

import math
from functools import cached_property
from typing import List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import fest
from opencivil.core.latex import Mathe, als_text, formeltext
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, aufgezaehlt, normstelle, verbunden
from opencivil.core.wert import Wert
from opencivil.material.arten import rollen
from opencivil.material.basis import Baustoffart
from opencivil.nachweis.qa_stahl_werte import KENNWERTE, Stahlwerte
from opencivil.querschnitt.gesetzwahl import Rechenwahl, Werkstoffsatz
from opencivil.stahlbau.querschnitt import Blechzustand, Teil, massgebende_klasse
from opencivil.stahlprofile.bleche import Halterung
from opencivil.verbund import widerstand as vw
from opencivil.verbund.querschnitt import Verbundquerschnitt

REFERENZ_FESTIGKEIT = "SIA 264:2014, 4.1.3, (1); 4.1.5; 4.3.2.1; 5.1.2.1"

#: Der Umrechnungsfaktor der Betondruckfestigkeit im plastischen Widerstand (5.1.2.1).
BETON_FAKTOR = 0.85

#: Was je Material gelesen wird, nach seiner Art.
_KENNWERTE = {
    Baustoffart.BAUSTAHL: KENNWERTE,
    Baustoffart.BETON: ("f_ck", "gamma_c"),
    Baustoffart.BETONSTAHL: ("f_yk", "f_yk_druck", "gamma_s", "f_yd", "f_yd_druck"),
    Baustoffart.PROFILBLECH: ("f_yp", "gamma_ap"),
}

#: Je Art der Teil des Ansatzes, mit und ohne Beiwert.
_ANSATZ = {
    Baustoffart.BAUSTAHL: (r"f_{yd} = \frac{f_y}{\gamma_a}", r"f_{yd} = f_y"),
    Baustoffart.BETON: (r"0.85\, f_{cd} = 0.85\, \frac{\eta_{fc}\, f_{ck}}{\gamma_c},\ "
                        r"\eta_{fc} = 1", r"0.85\, f_{ck}"),
    Baustoffart.BETONSTAHL: (r"f_{sd} = \frac{f_{sk}}{\gamma_s}", r"f_{sd} = f_{sk}"),
    Baustoffart.PROFILBLECH: (r"f_{ypd} = \frac{f_{yp}}{\gamma_{ap}}", r"f_{ypd} = f_{yp}"),
}

#: Je Art, was in der Tabelle der Festigkeiten ``f_k`` und ``γ`` sind.
_ZEICHEN = {
    Baustoffart.BAUSTAHL: (T("f_y in der Dicke der Gruppe"), T("γ_a = γ_M1 des Baustahls")),
    Baustoffart.BETON: ("f_ck", "γ_c"),
    Baustoffart.BETONSTAHL: ("f_sk", "γ_s"),
    Baustoffart.PROFILBLECH: ("f_yp", "γ_ap"),
}

SPANNUNG = r"\ [\mathrm{N}/\mathrm{mm}^2]"

#: Wie die Formel mit ``β`` in der Formelsammlung heisst -- in den Kennzahlen und je Lastfall.
MIT_BETA = T("Plastischer Biegewiderstand mit β")


def stoffbezuege(verbund: Verbundquerschnitt) -> List[Eingabebezug]:
    """Die Kennwerte aller Materialien des Querschnitts, als Eingaben."""
    stoffe = {g.stoff.id: g.stoff for g in verbund.gruppen}.values()
    return [stoff.bezug(k) for stoff in stoffe for k in _KENNWERTE[stoff.art]]


class Verbundwerte:
    """
    Die Festigkeiten der Gruppen eines Verbundquerschnitts -- siehe
    Dateikopf. ``beton_faktor`` rechnet die Druckfestigkeit des Betons um:
    0.85, im gefuellten Rohr der Verbundstuetze 1.0.
    """

    def __init__(self, verbund: Verbundquerschnitt, e: Eingaben, wahl: Rechenwahl,
                 beton_faktor: float = BETON_FAKTOR) -> None:
        self.verbund = verbund
        self.e = e
        self.beton_faktor = beton_faktor
        self.stahl = Stahlwerte(verbund.stahl, e, wahl)
        self.saetze = [wahl.satz(g.stoff) for g in verbund.gruppen]
        self.bemessung = [satz is Werkstoffsatz.BEMESSUNG for satz in self.saetze]

    def wert(self, g: int, kurz: str) -> Wert:
        """Ein Kennwert des Materials der Gruppe ``g``, unter seinem Namen -- ohne die Dicke."""
        return self.e[self.verbund.gruppen[g].stoff.eingabename(kurz)]

    def zahl(self, g: int, kurz: str) -> float:
        """Derselbe als Zahl: Spannungen in N/mm², Beiwerte rein."""
        si = self.wert(g, kurz).groesse.si
        return si if kurz.startswith("gamma") else si / 1e6

    def E(self, g: int) -> float:
        """
        Der Elastizitaetsmodul der Gruppe ``g`` in N/mm²: ``E_a``, ``E_cm`` oder
        ``E_s`` (:attr:`~opencivil.material.arten.Rollen.modul`).
        """
        return self.zahl(g, rollen(self.verbund.art(g)).modul)

    def gamma(self, g: int) -> float:
        """
        Der Beiwert der Gruppe ``g`` (:attr:`~opencivil.material.arten.Rollen.beiwert`) --
        beim Baustahl ``γ_M1``, im Verbund ``γ_a`` genannt; eins mit
        charakteristischen Werten.
        """
        return self.zahl(g, rollen(self.verbund.art(g)).beiwert) if self.bemessung[g] else 1.0

    def kennwert(self, g: int) -> float:
        """
        Die charakteristische Festigkeit: ``f_y`` in der Dicke der Gruppe,
        ``f_ck``, ``f_sk`` oder ``f_yp``.
        """
        art = self.verbund.art(g)
        if art is Baustoffart.BAUSTAHL:
            return self.stahl.zahl(g, "f_y")
        return self.zahl(g, Werkstoffsatz.CHARAKTERISTISCH.festigkeit(art))

    @cached_property
    def festigkeiten(self) -> List[Tuple[float, float]]:
        """Je Gruppe ``(zug, druck)`` in N/mm² -- siehe Dateikopf."""
        werte = []
        for g in range(len(self.verbund.gruppen)):
            art = self.verbund.art(g)
            if art is Baustoffart.BAUSTAHL:
                werte.append((self.stahl.f[g], self.stahl.f[g]))
            elif art is Baustoffart.BETON:
                werte.append((0.0, self.beton_faktor * self.zahl(g, "f_ck") / self.gamma(g)))
            elif art is Baustoffart.PROFILBLECH:
                werte.append((self.zahl(g, "f_yp") / self.gamma(g), 0.0))
            else:
                satz = self.saetze[g]
                werte.append((self.zahl(g, satz.stahl), self.zahl(g, satz.stahl_druck)))
        return werte

    @cached_property
    def druck_k(self) -> List[float]:
        """Je Gruppe gedrueckt mit γ = 1, in N/mm²: ``f_y``, der Beton umgerechnet, ``f_sk``."""
        werte = []
        for g in range(len(self.verbund.gruppen)):
            art = self.verbund.art(g)
            werte.append(self.kennwert(g) if art is Baustoffart.BAUSTAHL else
                         self.beton_faktor * self.zahl(g, "f_ck") if art is Baustoffart.BETON else
                         self.zahl(g, Werkstoffsatz.CHARAKTERISTISCH.stahl_druck))
        return werte

    @property
    def zug(self) -> List[float]:
        return [z for z, _ in self.festigkeiten]

    @property
    def druck(self) -> List[float]:
        return [d for _, d in self.festigkeiten]

    @property
    def eps(self) -> List[float]:
        """Je Gruppe des Stahls ``ε``."""
        return self.stahl.eps

    @cached_property
    def hochfest(self) -> bool:
        """Ob ein Baustahl S420 oder S460 ist (:data:`~opencivil.verbund.widerstand.HOCHFEST`)."""
        return any(self.zahl(g, "f_y") >= vw.HOCHFEST
                   for g in self.verbund.gruppen_der(Baustoffart.BAUSTAHL))

    def kurz(self) -> str:
        """Die Festigkeiten in einem Satz, fuer die Nachweise: sie stehen in den Kennzahlen."""
        teile = []
        for g, (zug, druck) in enumerate(self.festigkeiten):
            name = self.verbund.gruppen[g].name
            teile.append(T("{name} gedrückt {druck:.1f} N/mm²", name=name,
                           druck=druck) if zug == 0.0 else
                         T("{name} gezogen {zug:.1f} N/mm²", name=name, zug=zug)
                         if druck == 0.0 else
                         f"{name} {zug:.1f} N/mm²" if zug == druck else
                         T("{name} gezogen {zug:.1f}, gedrückt {druck:.1f} N/mm²",
                           name=name, zug=zug, druck=druck))
        return T("Festigkeiten wie in den Kennzahlen: {teile}.", teile=verbunden(teile, ", "))


def festigkeiten(p: Protokoll, werte: Verbundwerte) -> None:
    """Die Festigkeiten je Gruppe als Tabelle, mit dem Ansatz fuer die Arten, die vorkommen."""
    verbund = werte.verbund
    arten = [art for art in _ANSATZ if verbund.gruppen_der(art)]
    teile = []
    for art in arten:
        mit, ohne = _ANSATZ[art]
        teile.append(mit if any(werte.bemessung[g] for g in verbund.gruppen_der(art)) else ohne)
    blech = T(", das Blech nur gezogen") if Baustoffart.PROFILBLECH in arten else ""
    p.ansatz(r" \qquad ".join(teile),
             titel=T("Festigkeiten im plastischen Zustand – der Beton nur gedrückt{blech}",
                     blech=blech),
             referenz=REFERENZ_FESTIGKEIT, name="Festigkeiten im Verbundquerschnitt")
    p.tabelle(
        kopf=[T("Werkstoff"), "Art", Mathe(r"f_k" + SPANNUNG), Mathe(r"\gamma"),
              Mathe(formeltext((als_text(T("gezogen")), SPANNUNG))),
                  Mathe(formeltext((als_text(T("gedrückt")), SPANNUNG)))],
        zeilen=[[gruppe.name, verbund.art(g).beschriftung, Mathe(fest(werte.kennwert(g), 0)),
                 Mathe(fest(werte.gamma(g), 2)), Mathe(fest(zug, 1)), Mathe(fest(druck, 1))]
                for g, (gruppe, (zug, druck)) in enumerate(zip(verbund.gruppen,
                                                               werte.festigkeiten))],
        titel=T("Festigkeiten je Werkstoff"), ausrichtung="llrrrr")
    p.text(T("f_k ist {kennwerte}; γ ist {beiwerte}.",
             kennwerte=aufgezaehlt([_ZEICHEN[a][0] for a in arten], "oder"),
             beiwerte=aufgezaehlt([_ZEICHEN[a][1] for a in arten], "oder")))
    ohne = [g.name for g, b in zip(verbund.gruppen, werte.bemessung) if not b]
    if ohne:
        p.text(T("Mit charakteristischen Werten, ohne γ: {namen} – so wählt es die "
                 "Tragsicherheit.", namen=", ".join(ohne)))


def klassen(p: Protokoll, zustaende: Sequence[Blechzustand], freie: Sequence[Teil],
            titel: str) -> Tuple[int, str]:
    """
    Ob jedes Blech in Klasse 1 oder 2 liegt, als Tabelle -- und die Klasse
    des Querschnitts mit dem, was sie bestimmt, wie im Stahl
    (:func:`~opencivil.stahlbau.querschnitt.massgebende_klasse`). 3 heisst
    «über 2»; gedrueckte freie Flaechen zaehlen so.
    """
    if zustaende:
        p.tabelle(
            kopf=[T("Blech"), T("Grenzen nach"), Mathe(r"c/t"), Mathe(r"\alpha"),
                  Mathe(formeltext((als_text(T("Grenzen")), r"\ 1 / 2"))), T("Klasse")],
            zeilen=[_zeile(z) for z in zustaende], titel=titel, ausrichtung="llrrrr")
    if freie:
        # Die Namen der Flächen sind Namen, keine Sätze.
        p.text(T("Gedrückt und frei gezeichnet: {namen} – wie sie gehalten sind, weiss das "
                 "Werkzeug nicht: über Klasse 2.",
                 namen=", ".join(f"«{f.flaeche.name}»" for f in freie)))
    return massgebende_klasse(zustaende, freie)


def klasse_text(klasse: int) -> str:
    """Eine Klasse im Verbund: 1, 2 oder «über 2»."""
    return T("über 2") if klasse > 2 else f"{klasse}"


def _zeile(z: Blechzustand) -> List:
    rohr = z.blech.halterung is Halterung.ROHR
    tabelle = z.tabelle or f"SIA 263, {z.blech.halterung.tabelle}" + (", D/t" if rohr else "")
    return [z.name, normstelle(tabelle),
            Mathe(rf"{fest(z.blech.c, 1)}/{fest(z.blech.t, 1)} = {fest(z.schlankheit, 1)}"),
            Mathe("–" if rohr else fest(z.alpha, 2)),
            Mathe(" / ".join("–" if math.isinf(g) else fest(g, 1) for g in z.grenzen.werte[:2])),
            klasse_text(z.klasse)]


def beta(p: Protokoll, werte: Zwischenwerte, b: vw.Beta) -> Optional[Wert]:
    """
    ``β`` nach 5.1.2.2 an einer Nulllinie, mit ``x_p`` und ``h`` -- ``None``,
    wo es eins ist und nichts mindert. Ueber 0.4 rechnet der Fall nicht
    (:data:`~opencivil.verbund.widerstand.UEBER_FIGUR_1`) und kommt nicht
    hierher.
    """
    if b.verhaeltnis <= vw.BETA_AB:
        p.text(T("Ein Baustahl ist S420 oder S460, aber x_p/h = {b.x_p:.1f}/{b.h:.1f} = "
                 "{b.verhaeltnis:.3f} ≤ {vw.BETA_AB:g}: β = 1.", b=b, vw=vw))
        return None
    x_p = werte.laenge("x_p", "x_p", b.x_p * 1e-3,
                       T("Abstand der Nulllinie vom gedrückten Rand des Betons"))
    h = werte.laenge("h", "h", b.h * 1e-3, T("Höhe des Querschnitts quer zur Nulllinie"))
    wert = werte.zahl("beta", r"\beta", b.beta, T("Abminderungsbeiwert für S420 und S460"))
    p.formel(wert, rf"1 - {1.0 - vw.BETA_ENDE:g} \cdot \frac{{@x_p / @h - {vw.BETA_AB:g}}}"
                   rf"{{{vw.BETA_BIS:g} - {vw.BETA_AB:g}}}", {"x_p": x_p, "h": h},
             titel=T("Abminderung für S420 und S460, x_p/h über {vw.BETA_AB:g}", vw=vw),
             referenz=vw.REFERENZ_BETA, name="Abminderungsbeiwert β nach Figur 1")
    return wert
