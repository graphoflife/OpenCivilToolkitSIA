"""
opencivil/mauerwerk/konstruktion.py -- die Regeln der Konstruktion einer Wand.

VERANTWORTUNG:
Was SIA 266:2015, Kapitel 5, an eine Wand aus unbewehrtem Mauerwerk stellt
und sich aus ihrer Beschreibung prüfen lässt -- je ein Nachweis für die
ganze Wand (:data:`~opencivil.mauerwerk.nachweise.WAND`):

- die Mindestdicke (:class:`Mindestdicke`, 5.1.3.1): eine tragende Wand
  mindestens 115 mm dick und mindestens ein 28stel der Stockwerkshöhe, eine
  Schubwand mindestens 150 mm. Als Stockwerkshöhe gilt die Höhe der Wand
  h_w -- nach Vorgabe, nicht nachgeschlagen;
- das Überbindemass (:class:`Ueberbindemass`): längs der Wand mindestens
  ein Fünftel der Länge eines Steins (5.1.1.2), im Verband quer zur Wand
  mindestens 40 mm (5.1.1.3);
- die Einbindung einer Decke in eine Aussenwand (:class:`Deckeneinbindung`,
  5.1.3.4): bis 150 mm Dicke ganz, darüber in der Regel mindestens 120 mm.

Ob eine Wand tragend ist und ob sie Schub trägt, sagen ihre Lasten
(:attr:`~opencivil.mauerwerk.modell.Wand.tragend`,
:attr:`~opencivil.mauerwerk.modell.Wand.schubwand`); Steinlänge,
Überbindemasse und Einbindetiefe stehen in der Gruppe «Konstruktion» der
Vorgaben (:data:`~opencivil.mauerwerk.werk.KONSTRUKTION`).

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from opencivil.core.einheiten import M, Groesse
from opencivil.core.nachweis import NICHT_FUEHRBAR, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle, verbunden
from opencivil.mauerwerk.nachweise import Bedingung, Stelle, Stellenausgang, Wandnachweis

if TYPE_CHECKING:
    from opencivil.mauerwerk.werk import Wandbefund

#: Wo die Regeln stehen.
REFERENZ_DICKE = "SIA 266:2015, 5.1.3.1"
REFERENZ_LAENGS = "SIA 266:2015, 5.1.1.2"
REFERENZ_QUER = "SIA 266:2015, 5.1.1.3"
REFERENZ_DECKE = "SIA 266:2015, 5.1.3.4"

#: So dick ist eine tragende Wand mindestens, in m (5.1.3.1) ...
DICKE_TRAGEND = 0.115
#: ... und mindestens dieser Teil ihrer Höhe.
HOEHE_IN_DICKEN = 28.0
#: So dick ist eine Schubwand mindestens, in m (5.1.3.1).
DICKE_SCHUB = 0.150

#: Längs der Wand überdecken sich die Steine mindestens um diesen Teil ihrer Länge (5.1.1.2).
LAENGS = 1.0 / 5.0
#: Im Verband quer zur Wand mindestens um so viel, in m (5.1.1.3).
QUER = 0.040

#: Bis zu dieser Dicke in m bindet eine Decke ganz in eine Aussenwand ein (5.1.3.4) ...
GANZ_BIS = 0.150
#: ... darüber in der Regel mindestens so tief, in m.
EINBINDUNG = 0.120


def _anfang(p: Protokoll, nachweis: Wandnachweis, s: Stelle) -> Zwischenwerte:
    """Der Titel der Stelle in die Herleitung, ihre Zwischenwerte zurück."""
    p.titel(verbunden((nachweis.LANGNAME, s.name), " – "), ebene=3)
    return Zwischenwerte(f"{nachweis.id}.{s.kennung}")


class Mindestdicke(Wandnachweis):
    """Siehe Dateikopf."""

    LANGNAME = T("Mindestdicke")
    ART = "t"
    FELD = "mindestdicke"

    def ansatz(self, p: Protokoll, befund: "Wandbefund") -> None:
        p.erklaerung(
            T("Eine tragende Wand aus Mauerwerk braucht eine kleinste Dicke, absolut und im "
              "Verhältnis zur Höhe des Stockwerks; eine, die Schub in ihrer Ebene trägt, eine "
              "grössere."))
        p.annahme(T("Tragend ist eine Wand, die ausser ihrem Eigengewicht Lasten trägt; als "
                    "Stockwerkshöhe gilt die Höhe der Wand h_w – nach Vorgabe, nicht "
                    "nachgeschlagen."))

    def stelle(self, p: Protokoll, befund: "Wandbefund", s: Stelle) -> Stellenausgang:
        zw = _anfang(p, self, s)
        h = befund.wand.flaeche.hoehe
        t_w = zw.laenge("t_w", "t_w", befund.t, T("Dicke der Wand"), stellen=0)
        h_w = zw.wert("h_w", "h_w", Groesse.aus_si(h, M), 2, T("Höhe der Wand"))
        t_0 = zw.laenge("t_0", "t_0", DICKE_TRAGEND, T("Kleinste Dicke einer tragenden Wand"),
                        stellen=0)
        t_min = zw.laenge("t_min", r"t_{min}", max(DICKE_TRAGEND, h / HOEHE_IN_DICKEN),
                          T("Mindestdicke einer tragenden Wand"), stellen=0)
        p.formel(t_min, r"\max\left[@t;\ \frac{@h}{28}\right]", {"t": t_0, "h": h_w},
                 titel=T("Die Wand trägt ausser ihrem Eigengewicht Lasten"), referenz=REFERENZ_DICKE,
                 name="Mindestdicke einer tragenden Wand aus Mauerwerk")
        bedingungen = [Bedingung(T("Tragende Wand"), Vergleich(t_min, t_w), ("t_min", "t_w"))]
        if befund.wand.schubwand:
            t_S = zw.laenge("t_S", "t_S", DICKE_SCHUB, T("Mindestdicke einer Schubwand"), stellen=0)
            p.wert(t_S, titel=T("Eine Last schiebt die Wand in ihrer Ebene: eine Schubwand"),
                   referenz=REFERENZ_DICKE)
            bedingungen.append(Bedingung(T("Schubwand"), Vergleich(t_S, t_w), ("t_S", "t_w")))
        return self.strengste(p, s, bedingungen)


class Ueberbindemass(Wandnachweis):
    """Siehe Dateikopf."""

    LANGNAME = T("Überbindemass")
    ART = "ue"
    FELD = "ueberbindemass"

    def ansatz(self, p: Protokoll, befund: "Wandbefund") -> None:
        p.erklaerung(
            T("Die Steine zweier Lagen müssen sich überdecken, damit die Stossfugen nicht "
              "übereinander liegen und die Wand als Ganzes trägt: längs der Wand um einen Teil "
              "der Länge eines Steins, im Verband auch quer zur Wand."))

    def stelle(self, p: Protokoll, befund: "Wandbefund", s: Stelle) -> Stellenausgang:
        zw = _anfang(p, self, s)
        werte = befund.konstruktion
        l_St = zw.laenge("l_St", "l_{St}", werte["l_St"], T("Länge eines Steins"), stellen=0)
        ue = zw.laenge("ue", r"\ddot{u}", werte["ue"], T("Überbindemass"), stellen=0)
        ue_min = zw.laenge("ue_min", r"\ddot{u}_{min}", LAENGS * werte["l_St"],
                           T("Kleinstes Überbindemass"), stellen=0)
        p.formel(ue_min, r"\frac{@l}{5}", {"l": l_St},
                 titel=T("Kleinstes Überbindemass längs der Wand"), referenz=REFERENZ_LAENGS,
                 name="Kleinstes Überbindemass im Mauerwerk")
        bedingungen = [Bedingung(T("Längs der Wand"), Vergleich(ue_min, ue), ("ü_min", T("ü")))]
        if "ue_q" in werte:
            ue_q = zw.laenge("ue_q", r"\ddot{u}_q", werte["ue_q"], T("Überbindemass quer zur Wand"),
                             stellen=0)
            q_min = zw.laenge("ue_q_min", r"\ddot{u}_{q,min}", QUER,
                              T("Kleinstes Überbindemass quer zur Wand"), stellen=0)
            p.wert(q_min, titel=T("Kleinstes Überbindemass quer zur Wand, im Verband"),
                   referenz=REFERENZ_QUER)
            bedingungen.append(Bedingung(T("Quer zur Wand, im Verband"), Vergleich(q_min, ue_q),
                                         ("ü_q,min", "ü_q")))
        return self.strengste(p, s, bedingungen)


class Deckeneinbindung(Wandnachweis):
    """Siehe Dateikopf."""

    LANGNAME = T("Deckeneinbindung")
    ART = "D"
    FELD = "deckeneinbindung"

    def ansatz(self, p: Protokoll, befund: "Wandbefund") -> None:
        p.erklaerung(
            T("Liegt eine Decke nur auf einem Teil einer Aussenwand, etwa hinter einer Dämmung am"
              " Rand, drückt sie die Wand ausmittig. Eine dünne Aussenwand muss die Decke darum "
              "über ihre ganze Dicke tragen, eine dickere genügend tief."))

    def stelle(self, p: Protokoll, befund: "Wandbefund", s: Stelle) -> Stellenausgang:
        zw = _anfang(p, self, s)
        t_w = zw.laenge("t_w", "t_w", befund.t, T("Dicke der Wand"), stellen=0)
        a_D = zw.laenge("a_D", "a_D", befund.konstruktion["a_D"], T("Einbindetiefe der Decke"),
                        stellen=0)
        if a_D.groesse.si > befund.t + 1e-9:
            grund = (T("a_D = {a_D} mm ist grösser als die Wand dick ist, t_w = {t_w} mm – so "
                       "tief kann die Decke nicht einbinden.",
                       a_D=a_D.formatiert(), t_w=t_w.formatiert()))
            p.warnung(grund)
            return Stellenausgang(stelle=s, ausgang=NICHT_FUEHRBAR, begruendung=grund)
        if befund.t <= GANZ_BIS + 1e-9:
            p.text(T("t_w ≤ {ganz_bis:.0f} mm: die Decke bindet über die ganze Dicke der Wand ein"
                     " ({REFERENZ_DECKE}).",
                     ganz_bis=GANZ_BIS * 1000.0, REFERENZ_DECKE=normstelle(REFERENZ_DECKE)))
            return self.strengste(p, s, [Bedingung(T("Ganz eingebunden"), Vergleich(t_w, a_D),
                                                   ("t_w", "a_D"))])
        a_min = zw.laenge("a_min", r"a_{D,min}", EINBINDUNG, T("Kleinste Einbindetiefe der Decke"),
                          stellen=0)
        p.wert(a_min, titel=T("t_w > {ganz_bis:.0f} mm: so tief bindet die Decke in der Regel "
                              "mindestens ein", ganz_bis=GANZ_BIS * 1000.0), referenz=REFERENZ_DECKE)
        return self.strengste(p, s, [Bedingung(T("Teilweise eingebunden"), Vergleich(a_min, a_D),
                                               ("a_D,min", "a_D"))])
