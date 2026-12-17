"""
opencivil/nachweis/konstruktive_regeln.py -- die konstruktiven Regeln der Platte.

VERANTWORTUNG:
Drei Regeln der Norm haelt die Bewehrung einer Platte ein, gleich wie sie
belastet ist (Benutzer, 2026-12-03: «drei fest, zwei als Hinweis»):

* **Teilung**: die Staebe der Hauptbewehrung -- der x-Lagen -- liegen
  hoechstens ``min(1.2 h; 300 mm)`` auseinander (SIA 262:2025, 5.5.3.1);
* **lichter Abstand**: zwischen zwei Staeben einer Lage bleibt mindestens
  ``max(D_max; ⌀; 20 mm)`` frei (5.2.3.2), in jeder Lage;
* **Buegelgehalt**: traegt die Platte Buegel, ist ihr Gehalt mindestens der
  von Gl. (116) (5.5.3.4 mit 5.5.2.2).

Eingegebene Bewehrung, die eine verletzt, ist rot wie jeder Nachweis, der
nicht aufgeht. Zwei Regeln laesst die Norm mit Ausnahmen zu, und sie stehen
darum nur als grauer Hinweis da, in der Herleitung und bei der Bewehrung:
Staebe dicker als 30 mm (5.2.1) und eine Querbewehrung unter 20 % der
Hauptbewehrung ihrer Seite (5.5.3.2).

BEREICH DER GROESSTEN BEANSPRUCHUNG:
Die Teilung gilt dort. Das Werkzeug nimmt an, der Querschnitt der Platte sei
dieser Bereich -- er ist der, den man nachweist. Wo er es nicht ist, schaltet
man die Regeln aus; ausgeschaltet rechnen sie still weiter wie jeder Nachweis.

DIE SUCHE:
Die Bewehrungssuche haelt dieselben Regeln ein, statt gegen sie zu suchen
(:mod:`opencivil.bewehrungssuche`): sie versucht keine Teilung ueber
``s_max``, keinen Schritt unter den lichten Abstand und keinen Buegel unter
dem kleinsten Gehalt -- mit denselben Funktionen wie hier. Gegen eine
y-Lage, die der Benutzer gelegt hat, koennte sie nichts tun.

GRUND UND ZULAGE:
Liegen in einer Lage beide, liegen sie abwechselnd: jeder Stab der weiter
geteilten Reihe mitten zwischen zwei Staeben der enger geteilten
(:func:`lagenabstaende`) -- nach Vorgabe, nicht nachgeschlagen. Gleich
geteilt halbiert die Zulage so die Teilung; verschieden geteilt bleibt die
engere der groesste Achsabstand.

EINHEITEN:
Alles in SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Eingabebezug, Eingaben
from opencivil.core.einheiten import PROZENT, Groesse
from opencivil.core.latex import angabe, vergleich
from opencivil.core.nachweis import (
    VERFEHLT, Fallausgang, Fallbefund, Nachweis, NachweisUrteil, Vergleich, grad_def,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle, verbunden
from opencivil.core.wert import Wert, WertDef
from opencivil.nachweis.querkraft_buegel import buegelteilung_y
from opencivil.querschnitt.lagenaufbau import Postenbezug
from opencivil.querschnitt.platte import Bewehrungslage, Plattenquerschnitt, Richtung
from opencivil.querschnitt.zugseite import Zugseite


# ===========================================================================
# Die Regeln -- fuer Nachweis und Suche dieselben
# ===========================================================================

REFERENZ_TEILUNG = "SIA 262:2025, 5.5.3.1"
#: Die groesste Teilung der Hauptbewehrung: so viele Plattendicken ...
TEILUNG_IN_DICKEN = 1.2
#: ... und hoechstens so viel, in m.
TEILUNG_HOECHSTENS = 0.300

REFERENZ_ABSTAND = "SIA 262:2025, 5.2.3.2"
#: Der lichte Abstand zweier Staebe wenigstens, in m -- dazu Groesstkorn und Durchmesser.
ABSTAND_MINDESTENS = 0.020

REFERENZ_BUEGEL = normstelle("SIA 262:2025, 5.5.3.4; 5.5.2.2, Gl. (116)")
#: Gl. (116): der kleinste Gehalt bei f_ck = 30 N/mm² und f_yk = 500 N/mm².
GEHALT_GRUNDWERT = 0.001
F_CK_BEZUG = 30e6
F_YK_BEZUG = 500e6

REFERENZ_DURCHMESSER = "SIA 262:2025, 5.2.1"
#: Dicker als das nur ausnahmsweise, in m ...
DURCHMESSER_AUSNAHME = 0.030
#: ... und dicker als das sieht die Norm keine Staebe vor.
DURCHMESSER_HOECHSTENS = 0.040

REFERENZ_QUER = "SIA 262:2025, 5.5.3.2"
#: Die Querbewehrung einer Seite wenigstens, als Anteil ihrer Hauptbewehrung.
QUER_ANTEIL = 0.20

#: Was die Herleitung zu Grund und Zulage annimmt -- siehe Dateikopf.
ABWECHSELND = (
    T("Grundbewehrung und Zulage liegen abwechselnd: jeder Stab der weiter geteilten Reihe mitten"
      " zwischen zwei Stäben der enger geteilten – nach Vorgabe, nicht nachgeschlagen."))


def groesste_teilung(h: float) -> float:
    """Die groesste Teilung der Hauptbewehrung einer Platte der Dicke ``h`` (5.5.3.1)."""
    return min(TEILUNG_IN_DICKEN * h, TEILUNG_HOECHSTENS)


def kleinster_lichter_abstand(d_max: float, durchmesser: Sequence[float]) -> float:
    """Der kleinste lichte Abstand zwischen Staeben dieser Durchmesser (5.2.3.2)."""
    return max(d_max, ABSTAND_MINDESTENS, *durchmesser)


def buegelgehalt(a_s: float, s_x: float, s_y: float) -> float:
    """Der Gehalt eines Buegelrasters: ein Schenkel ``a_s`` je Flaeche ``s_x · s_y``."""
    return a_s / (s_x * s_y)


def kleinster_buegelgehalt(f_ck: float, f_yk: float) -> float:
    """Der kleinste Gehalt einer Querkraftbewehrung, Gl. (116) -- Festigkeiten in Pa."""
    return GEHALT_GRUNDWERT * math.sqrt(f_ck / F_CK_BEZUG) * F_YK_BEZUG / f_yk


@dataclass(frozen=True)
class Stabreihe:
    """Gleiche Staebe in gleichem Abstand -- ein Posten einer Lage, in m."""

    durchmesser: float
    teilung: float


def lagenabstaende(reihen: Sequence[Stabreihe]) -> Tuple[float, float]:
    """
    Groesster Achsabstand und lichter Abstand einer Lage aus einer oder zwei
    Reihen -- zwei liegen abwechselnd (siehe Dateikopf). Der kleinste lichte
    Abstand liegt dann zwischen einem Stab der engeren Reihe und dem der
    anderen daneben.
    """
    if len(reihen) == 1:
        r = reihen[0]
        return r.teilung, r.teilung - r.durchmesser
    g, z = reihen
    eng = min(g.teilung, z.teilung)
    weit = eng / 2.0 if math.isclose(g.teilung, z.teilung) else eng
    return weit, eng / 2.0 - (g.durchmesser + z.durchmesser) / 2.0


# ===========================================================================
# Der Nachweis
# ===========================================================================

@dataclass
class Regelfall(Fallausgang):
    """Wie eine Regel an einer Lage -- oder an den Buegeln -- ausging."""

    regel: str
    lage: Optional[int] = None


@dataclass
class Regelbefund(Fallbefund):
    """Die Faelle in der Folge ihrer Urteile, dazu die grauen Hinweise."""

    hinweise: List[str] = field(default_factory=list)


@dataclass(frozen=True)
class _Reihe:
    """Ein Posten in der Herleitung: Bezug, Teilung als Wert und die Zahlen."""

    posten: Postenbezug
    teilung: Wert
    reihe: Stabreihe


def _mm(si: float) -> str:
    """Eine Laenge in mm fuer einen Satz: ganz, wo sie ganz ist, sonst auf 0.1 mm."""
    text = f"{si * 1e3:.1f}".removesuffix(".0")
    return text.replace("-", "−")


def _prozent(si: float) -> str:
    return f"{si * 100:.3f} %"


class KonstruktiveRegeln(Nachweis):
    """Teilung, lichter Abstand und Buegelgehalt einer Platte -- siehe Dateikopf."""

    THEMA = T("Konstruktive Regeln")
    ART = "KR"

    EINLEITUNG = (
        T("Drei Regeln der Norm hält die Bewehrung einer Platte ein, gleich wie sie belastet ist:"
          " die Stäbe der Hauptbewehrung liegen nicht zu weit auseinander, keine zwei Stäbe einer"
          " Lage liegen zu nah beieinander, und wo Bügel liegen, sind es nicht zu wenige. Die "
          "Teilung gilt im Bereich der grössten Beanspruchung; als dieser Bereich gilt der "
          "Querschnitt der Platte – wo er es nicht ist, schaltet man die Regeln aus."))

    def __init__(self, querschnitt: Plattenquerschnitt) -> None:
        self.querschnitt = q = querschnitt
        basis = f"{q.id}.nachweis.konstruktion"
        self.lagen: List[Bewehrungslage] = [l for l in q.lagen if l.vorhanden]
        self.posten_je_lage: Dict[int, List[Postenbezug]] = {
            l.nummer: q.posten_der_lage(l) for l in self.lagen}
        self.d_teilung: Dict[int, WertDef] = {
            l.nummer: grad_def(f"{basis}.teilung.lage{l.nummer}.erfuellungsgrad",
                               rf"\alpha_{{eff,KR,s,{l.nummer}}}",
                               T("Erfüllungsgrad Teilung – {l.nummer}. Lage", l=l),
                               REFERENZ_TEILUNG)
            for l in self.lagen if l.richtung is Richtung.X}
        self.d_abstand: Dict[int, WertDef] = {
            l.nummer: grad_def(f"{basis}.abstand.lage{l.nummer}.erfuellungsgrad",
                               rf"\alpha_{{eff,KR,a,{l.nummer}}}",
                               T("Erfüllungsgrad lichter Abstand – {l.nummer}. Lage", l=l),
                               REFERENZ_ABSTAND)
            for l in self.lagen}
        self.buegel = q.querkraftbewehrung if q.hat_buegel else None
        self.d_buegel: Optional[WertDef] = None if self.buegel is None else grad_def(
            f"{basis}.buegel.erfuellungsgrad", r"\alpha_{eff,KR,w}",
            T("Erfüllungsgrad Bügelgehalt"), REFERENZ_BUEGEL)

        bezuege = [Eingabebezug(n, q.id_von(n)) for n in ("h", "b", "b_y", "D_max")]
        for liste in self.posten_je_lage.values():
            for p in liste:
                bezuege += p.bezuege("phi", "a_s")
                if p.posten.ueber_abstand:
                    bezuege.append(Eingabebezug(p.name("s"), q.id_von(f"lage.{p.marke}.s")))
        if self.buegel is not None:
            bezuege += [
                Eingabebezug("phi_V", q.id_von("querkraft.phi")),
                Eingabebezug("a_s_V", q.id_von("querkraft.a_s")),
                Eingabebezug("s_x", q.id_von("querkraft.s_x")),
                Eingabebezug("menge_y", q.id_von("querkraft.s_y" if self.buegel.ueber_abstand_y
                                                 else "querkraft.n_y")),
                q.beton.bezug("f_ck"),
                self.buegel.stahl.bezug("f_yk"),
            ]
        ausgaben = [*self.d_teilung.values(), *self.d_abstand.values()]
        if self.d_buegel is not None:
            ausgaben.append(self.d_buegel)
        super().__init__(basis, ausgaben=ausgaben, bezuege=bezuege,
                         titel=verbunden((self.THEMA, q.name), " – "), referenz=REFERENZ_TEILUNG,
                         abschnitt=q.abschnitt)

    # -- Rechnen ------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        werte = Zwischenwerte(self.id)
        befund = Regelbefund()
        p.titel(self.THEMA)
        p.erklaerung(self.EINLEITUNG)
        if any(len(liste) == 2 for liste in self.posten_je_lage.values()):
            p.annahme(ABWECHSELND)
        reihen = {n: [self._reihe(p, e, werte, q) for q in liste]
                  for n, liste in self.posten_je_lage.items()}

        faelle: List[Tuple[WertDef, Regelfall]] = []
        if self.d_teilung:
            p.titel(T("Teilung der Hauptbewehrung"), ebene=3)
            s_max = werte.laenge("s_max", "s_{max}", groesste_teilung(e.g("h").si))
            p.formel(s_max, rf"\min\left({TEILUNG_IN_DICKEN:g} \cdot @h;\ "
                            rf"{TEILUNG_HOECHSTENS * 1e3:g}\ \mathrm{{mm}}\right)",
                     {"h": e["h"]}, titel=T("Grösste Teilung der Hauptbewehrung"),
                     referenz=REFERENZ_TEILUNG)
            for n, ziel in self.d_teilung.items():
                faelle.append((ziel, self._teilung(p, werte, n, reihen[n], s_max)))
        p.titel(T("Lichter Abstand"), ebene=3)
        for n, ziel in self.d_abstand.items():
            faelle.append((ziel, self._abstand(p, e, werte, n, reihen[n])))
        if self.d_buegel is not None:
            p.titel(T("Bügelgehalt"), ebene=3)
            faelle.append((self.d_buegel, self._buegelgehalt(p, e, werte)))

        befund.hinweise = self._hinweise(e)
        for text in befund.hinweise:
            p.hinweis(text)
        urteile: List[NachweisUrteil] = []
        for ziel, fall in faelle:
            befund.ergebnisse.append(fall)
            name = fall.regel if fall.lage is None else T("{fall.regel} {fall.lage}. Lage",
                                                          fall=fall)
            urteile.append(self.urteil(ziel, name, fall.ausgang, fall.begruendung))
        self.protokoll_massgebend(p, urteile)
        return Ausfuehrung({}, self.teilurteile(urteile), befund)

    def _reihe(self, p: Protokoll, e: Eingaben, werte: Zwischenwerte,
               q: Postenbezug) -> _Reihe:
        """
        Ein Posten als Reihe: seine Teilung -- angegeben, oder aus der
        Stabzahl ueber die Breite seiner Richtung, mit ihrer Zeile.
        """
        if q.posten.ueber_abstand:
            teilung = e[q.name("s")]
        else:
            breite = e[q.lage.richtung.breite]
            anzahl = float(q.posten.anzahl)
            n = werte.zahl(f"n_{q.marke}", f"n_{{{q.index}}}", anzahl,
                           stellen=0 if anzahl.is_integer() else 2)
            teilung = werte.laenge(f"s_{q.marke}", f"s_{{{q.index}}}",
                                   breite.groesse.si / anzahl)
            p.formel(teilung, r"\frac{@breite}{@anzahl}", {"breite": breite, "anzahl": n},
                     titel=T("Teilung aus der Stabzahl – {q.bezeichnung}", q=q),
                     name="Teilung aus der Stabzahl")
        return _Reihe(q, teilung, Stabreihe(e.g(q.name("phi")).si, teilung.groesse.si))

    def _teilung(self, p: Protokoll, werte: Zwischenwerte, n: int,
                 reihen: List[_Reihe], s_max: Wert) -> Regelfall:
        """Der groesste Achsabstand einer x-Lage gegen ``s_max``."""
        weit, _ = lagenabstaende([r.reihe for r in reihen])
        titel = T("Teilung – {n}. Lage", n=n)
        if len(reihen) == 1:
            s = reihen[0].teilung
            v = Vergleich(s, s_max)
            v.bedingung(p, titel)
        else:
            g, z = reihen
            s = werte.laenge(f"s_{n}", f"s_{{{g.posten.lage.index}}}", weit)
            v = Vergleich(s, s_max)
            gleich = math.isclose(g.reihe.teilung, z.reihe.teilung)
            p.formel(s, r"\frac{@s}{2}" if gleich else r"\min\left(@s_g;\ @s_z\right)",
                     {"s": g.teilung} if gleich else {"s_g": g.teilung, "s_z": z.teilung},
                     titel=T("Grösster Achsabstand – {n}. Lage", n=n),
                     name="Grösster Achsabstand einer Lage",
                     nachsatz=vergleich(r"\le", angabe(s_max), v.erfuellt))
        v.zeile(p, self.d_teilung[n])
        smax = s_max.groesse.si
        return Regelfall(
            regel=T("Teilung"), lage=n, ausgang=v,
            begruendung=(T("{n}. Lage: Stäbe {weit} mm auseinander ≤ s_max = {smax} mm.",
                           n=n, weit=_mm(weit), smax=_mm(smax)) if v.erfuellt else
                         T("{n}. Lage: Stäbe {weit} mm auseinander > s_max = {smax} mm "
                           "({referenz}).", n=n, weit=_mm(weit), smax=_mm(smax),
                           referenz=REFERENZ_TEILUNG)))

    def _abstand(self, p: Protokoll, e: Eingaben, werte: Zwischenwerte, n: int,
                 reihen: List[_Reihe]) -> Regelfall:
        """Der lichte Abstand einer Lage gegen den kleinsten."""
        _, licht = lagenabstaende([r.reihe for r in reihen])
        index = reihen[0].posten.lage.index
        a = werte.laenge(f"a_{n}", f"a_{{{index}}}", licht)
        titel = T("Lichter Abstand – {n}. Lage", n=n)
        if len(reihen) == 1:
            r = reihen[0]
            phis = {"phi": e[r.posten.name("phi")]}
            p.formel(a, "@s - @phi", {"s": r.teilung, **phis}, titel=titel,
                     name="Lichter Abstand einer Lage")
        else:
            g, z = reihen
            phis = {"phi_g": e[g.posten.name("phi")], "phi_z": e[z.posten.name("phi")]}
            if math.isclose(g.reihe.teilung, z.reihe.teilung):
                vorlage, teilungen = r"\frac{@s}{2}", {"s": g.teilung}
            else:
                vorlage = r"\frac{\min\left(@s_g;\ @s_z\right)}{2}"
                teilungen = {"s_g": g.teilung, "s_z": z.teilung}
            p.formel(a, vorlage + r" - \frac{@phi_g + @phi_z}{2}", {**teilungen, **phis},
                     titel=titel, name="Lichter Abstand einer Lage")
        if licht <= 0.0:
            # Ein Vergleich gaebe hier nichts her: mit negativem Abstand wuerde
            # der Grad unendlich.
            begruendung = (T("{n}. Lage: zwischen den Stäben bleibt kein Platz, lichter Abstand "
                             "{_mm_licht} mm ({REFERENZ_ABSTAND}).",
                             n=n, _mm_licht=_mm(licht), REFERENZ_ABSTAND=REFERENZ_ABSTAND))
            p.text(begruendung)
            return Regelfall(regel=T("Lichter Abstand"), lage=n, ausgang=VERFEHLT,
                             begruendung=begruendung)

        kleinster = kleinster_lichter_abstand(e.g("D_max").si,
                                              [r.reihe.durchmesser for r in reihen])
        a_min = werte.laenge(f"a_min_{n}", f"a_{{min,{index}}}", kleinster)
        v = Vergleich(a_min, a)
        durchmesser = r";\ ".join(f"@{k}" for k in phis)
        p.formel(a_min, rf"\max\left(@D;\ {durchmesser};\ "
                        rf"{ABSTAND_MINDESTENS * 1e3:g}\ \mathrm{{mm}}\right)",
                 {"D": e["D_max"], **phis}, titel=T("Kleinster lichter Abstand – {n}. Lage", n=n),
                 name="Kleinster lichter Abstand der Bewehrung", referenz=REFERENZ_ABSTAND,
                 nachsatz=vergleich(r"\le", angabe(a), v.erfuellt))
        v.zeile(p, self.d_abstand[n])
        return Regelfall(
            regel=T("Lichter Abstand"), lage=n, ausgang=v,
            begruendung=(T("{n}. Lage: lichter Abstand {licht} mm ≥ a_min = {a_min} mm.",
                           n=n, licht=_mm(licht), a_min=_mm(kleinster)) if v.erfuellt else
                         T("{n}. Lage: lichter Abstand {licht} mm < a_min = {a_min} mm "
                           "({referenz}).", n=n, licht=_mm(licht), a_min=_mm(kleinster),
                           referenz=REFERENZ_ABSTAND)))

    def _buegelgehalt(self, p: Protokoll, e: Eingaben, werte: Zwischenwerte) -> Regelfall:
        """
        Der Gehalt der Buegel gegen Gl. (116). Eine Stabzahl in y gilt ueber
        die betrachtete Breite ``b`` -- wie im Querkraftnachweis.
        """
        A, s_x, menge = e["a_s_V"], e["s_x"], e["menge_y"]
        gehalt = buegelgehalt(A.groesse.si, s_x.groesse.si,
                              buegelteilung_y(self.buegel, e.g("b").si, menge.groesse.si))
        if self.buegel.ueber_abstand_y:
            vorlage, eingaben = r"\frac{@A}{@s_x \cdot @s_y}", {"A": A, "s_x": s_x, "s_y": menge}
        else:
            vorlage = r"\frac{@A \cdot @n}{@s_x \cdot @b}"
            eingaben = {"A": A, "n": menge, "s_x": s_x, "b": e["b"]}
        rho = werte.wert("rho_w", r"\rho_w", Groesse.aus_si(gehalt, PROZENT), 3)
        p.formel(rho, vorlage, eingaben, titel=T("Querkraftbewehrungsgehalt"),
                 name="Querkraftbewehrungsgehalt einer Platte")

        f_ck = e[self.querschnitt.beton.eingabename("f_ck")]
        f_yk = e[self.buegel.stahl.eingabename("f_yk")]
        kleinster = kleinster_buegelgehalt(f_ck.groesse.si, f_yk.groesse.si)
        rho_min = werte.wert("rho_w_min", r"\rho_{w,min}", Groesse.aus_si(kleinster, PROZENT), 3)
        v = Vergleich(rho_min, rho)
        p.formel(rho_min,
                 rf"{GEHALT_GRUNDWERT:g} \cdot \sqrt{{\frac{{@f_ck}}"
                 rf"{{{F_CK_BEZUG / 1e6:g}\ \mathrm{{N}}/\mathrm{{mm}}^{{2}}}}}} \cdot "
                 rf"\frac{{{F_YK_BEZUG / 1e6:g}\ \mathrm{{N}}/\mathrm{{mm}}^{{2}}}}{{@f_yk}}",
                 {"f_ck": f_ck, "f_yk": f_yk}, titel=T("Kleinster Querkraftbewehrungsgehalt"),
                 referenz=REFERENZ_BUEGEL, nachsatz=vergleich(r"\le", angabe(rho), v.erfuellt))
        v.zeile(p, self.d_buegel)
        return Regelfall(
            regel=T("Bügelgehalt"), ausgang=v,
            begruendung=(T("Bügel: ρ_w = {rho} ≥ ρ_w,min = {rho_min}.", rho=_prozent(gehalt),
                           rho_min=_prozent(kleinster)) if v.erfuellt else
                         T("Bügel: ρ_w = {rho} < ρ_w,min = {rho_min} ({referenz}).",
                           rho=_prozent(gehalt), rho_min=_prozent(kleinster),
                           referenz=REFERENZ_BUEGEL)))

    # -- Hinweise -----------------------------------------------------------

    def _hinweise(self, e: Eingaben) -> List[str]:
        """
        Was die Norm nur mit Ausnahmen zulaesst: dicke Staebe (5.2.1) und
        eine schwache Querbewehrung (5.5.3.2) -- grau, kein Urteil.
        """
        hinweise = []
        dicke = [(q.bezeichnung, e.g(q.name("phi")).si)
                 for liste in self.posten_je_lage.values() for q in liste]
        if self.buegel is not None:
            dicke.append((T("Bügel"), e.g("phi_V").si))
        for was, phi in dicke:
            if phi > DURCHMESSER_HOECHSTENS:
                hinweise.append(T("{was} ⌀{phi}: dicker als {grenze} mm – so dicke Stäbe sieht die "
                                  "Norm nicht vor ({referenz}).", was=was, phi=_mm(phi),
                                  grenze=_mm(DURCHMESSER_HOECHSTENS),
                                  referenz=REFERENZ_DURCHMESSER))
            elif phi > DURCHMESSER_AUSNAHME:
                hinweise.append(T("{was} ⌀{phi}: dicker als {grenze} mm – die Norm sieht das nur "
                                  "ausnahmsweise vor ({referenz}).", was=was, phi=_mm(phi),
                                  grenze=_mm(DURCHMESSER_AUSNAHME), referenz=REFERENZ_DURCHMESSER))

        for seite in (Zugseite.UNTEN, Zugseite.OBEN):
            je_meter = {r: self._je_meter(e, seite, r) for r in Richtung}
            haupt, quer = je_meter[Richtung.X], je_meter[Richtung.Y]
            if haupt <= 0.0 or quer >= QUER_ANTEIL * haupt:
                continue
            # Abgerundet: 19.96 % hiesse gerundet «20 %» neben «mindestens 20 %».
            anteil = math.floor(quer / haupt * 1000.0) / 10.0
            was = (T("keine Querbewehrung y") if quer <= 0.0 else
                   T("Querbewehrung y {anteil:.1f} % der Hauptbewehrung x", anteil=anteil))
            werte = dict(was=was, quer_anteil=QUER_ANTEIL * 100, REFERENZ_QUER=REFERENZ_QUER)
            hinweise.append(
                T("Unten: {was} – die Norm sieht mindestens {quer_anteil:.0f} % vor "
                  "({REFERENZ_QUER}).", **werte) if seite is Zugseite.UNTEN else
                T("Oben: {was} – die Norm sieht mindestens {quer_anteil:.0f} % vor "
                  "({REFERENZ_QUER}).", **werte))
        return hinweise

    def _je_meter(self, e: Eingaben, seite: Zugseite, richtung: Richtung) -> float:
        """Die Bewehrung einer Richtung auf einer Seite, je Meter Breite."""
        breite = e.g(richtung.breite).si
        return sum(e.g(q.name("a_s")).si / breite
                   for l in self.lagen if l.seite is seite and l.richtung is richtung
                   for q in self.posten_je_lage[l.nummer])
