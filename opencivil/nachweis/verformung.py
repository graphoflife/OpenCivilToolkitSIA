"""
opencivil/nachweis/verformung.py -- die Durchbiegung der Platte.

VERANTWORTUNG:
Haelt je Verformungsfall die wirksame Durchbiegung gegen ihren Grenzwert::

    omega_I  = 1 + phi
    omega_II = (1 - 20 rho') / (10 rho^0.7) · (0.75 + 0.1 phi) · (h/d)^3
    omega_w  = max(omega_I; omega_II)
    w_eff   = omega_w · w
    w_max   = L / 350
    alpha   = w_max / w_eff

``w`` gibt der Benutzer an, ermittelt mit der Steifigkeit E_cm. Der
Vergroesserungsfaktor omega_w -- in der Norm w/w_c -- fuehrt sie auf die
Durchbiegung unter Dauerlast.

UNGERISSEN UND GERISSEN, DAS GROESSERE:
Ungerissen vergroessert nur das Kriechen (SIA 262:2025, 4.4.3.2.4, (103)),
weitgehend gerissen gilt (104) in 4.4.3.2.5; die wahre Durchbiegung liegt
dazwischen (4.4.3.2.6). Gehalten wird darum das Groessere. Stark bewehrt ist
das (103): bei phi = 2, h/d = 1.2 und ohne Gegenbewehrung ab rho = 1.6 %.
Bis 2026-12-22 galt immer (104), dort zu guenstig.

DIE NORMALKRAFT:
Beide Gleichungen kennen sie nicht. Druck verkleinert die Durchbiegung, Zug
vergroessert sie (4.4.3.2.5); um wie viel, sagt die Norm nicht. Druck liegt
damit sicher; hat eine Kombination Zug, steht es als Hinweis unter der Tabelle.

EIN FAKTOR JE SEITE, NICHT JE FALL:
``rho = A_s/(b·d)`` gehoert zur gezogenen Seite, ``rho' = A_s'/(b·d)`` zur
Gegenseite -- beide mit dem ``d`` der gezogenen Seite (SIA 262:2025,
4.4.3.2.5). Bis 2026-11-14 bezog sich ``rho'`` auf die statische Hoehe der
Gegenseite; im Beispiel aenderte das omega_w um ein Promille. Der Faktor
haengt nur an der Platte und an der gezogenen Seite:
:class:`Vergroesserungsfaktor` rechnet ihn je Seite mit x-Bewehrung, immer
-- unten omega_w, oben omega_w' --, denn die Zusammenfassung zeigt beide als
Kennzahl (Benutzer, 2026-10-16). Der Nachweis liest ihn fuer jeden Fall
seiner Seite. Die x-Posten einer Seite zaehlen zusammen, in ihrem
Schwerpunkt. Fehlt die Gegenseite, ist ``rho' = 0``; fehlt die gezogene,
gibt es keinen Faktor, und der Fall laesst sich nicht nachweisen. Ab
``rho' = 5 %`` waere (104) nicht mehr positiv und gilt nicht: dann gibt es
keinen Nachweis, auch nicht mit (103) allein.

Das phi gehoert der Verformung der Platte, Vorgabe 2; die Norm bestimmt es
nach 3.1.2.6.

DIE NORM:
``w`` mit E_cm heisst mit ``gamma_cE = 1.0`` (4.2.1.16). Den Grenzwert gibt
SIA 262 an SIA 260 weiter (4.4.3.1.1): L/350 steht in SIA 260:2013,
Anhang A, Tabelle 3, unter haeufiger Last fuer Funktionstuechtigkeit und
Komfort; welches Kriterium gilt, legt das Projekt fest (4.4.3.2.1). Die
Tabelle meint dort nur einen Teil der Durchbiegung -- was nach dem Einbau
der Einbauten dazukommt, oder was die veraenderlichen Lasten bewirken.
Gehalten wird die ganze samt Kriechen; das liegt sicher.

EINHEITEN:
Alles in SI-Basis; ``w`` in mm und ``L`` in m kommen als Groessen.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Dict, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Eingabebezug, Eingaben, Prozedur
from opencivil.core.nachweis import (
    Fallausgang, NachweisUrteil, Teilnachweis, Vergleich, grade_je_fall,
)
from opencivil.core.einheiten import EINHEITSLOS, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Kennzahl, Wert, WertDef, kennung_aus
from opencivil.querschnitt.lagenaufbau import Postenbezug, lage_aus_posten, protokoll_lage
from opencivil.querschnitt.platte import Richtung
from opencivil.querschnitt.zugseite import UM_Y, Zugseite

#: Vorgabe der Kriechzahl phi im Vergroesserungsfaktor -- Klima und
#: Belastungsalter, eine Annahme ueber das Bauwerk.
KRIECHZAHL = 2.0

#: ``w_max = L / GRENZE`` -- SIA 260:2013, Anhang A, Tabelle 3 (siehe
#: Dateikopf). Daneben stehen dort L/500 (selten, sproede Einbauten) und
#: L/300 (quasi-staendig, Aussehen).
GRENZE = 350.0

#: Woher Faktor und Grenzwert kommen.
REFERENZ_UNGERISSEN = "SIA 262:2025, 4.4.3.2.4, (103)"
REFERENZ_GERISSEN = "SIA 262:2025, 4.4.3.2.5, (104)"
REFERENZ_FAKTOR = "SIA 262:2025, 4.4.3.2.4, (103); 4.4.3.2.5, (104)"
REFERENZ_GRENZE = "SIA 260:2013, Anhang A, Tabelle 3"

#: Der Titel des Bewehrungsgehalts je Seite, ein ganzer Satz: «{seite}»
#: setzte ein deutsches «unten» in jede Sprache.
_GEHALT = {Zugseite.UNTEN: T("Bewehrungsgehalt unten"), Zugseite.OBEN: T("Bewehrungsgehalt oben")}

#: Wie der Faktor einer Seite heisst: omega_w fuer Zug unten, omega_w' fuer
#: Zug oben (Benutzer, 2026-10-16). Ziehen kann ein Fall die Seiten der
#: Platte, :data:`~opencivil.querschnitt.zugseite.UM_Y`: unten im Feld, oben
#: am Kragarm oder ueber der Stuetze.
SYMBOL = {Zugseite.UNTEN: r"\omega_w", Zugseite.OBEN: r"\omega_w'"}

#: Der Faktor der gerissenen Platte allein, je Seite.
SYMBOL_GERISSEN = {Zugseite.UNTEN: r"\omega_{II}", Zugseite.OBEN: r"\omega_{II}'"}

#: Was der Faktor nicht kennt -- steht, wo eine Kombination die Platte zieht.
ZUG_FEHLT = T(
    "Die Platte steht unter Zug. Er vergrössert die Durchbiegung, und der Faktor ω_w kennt ihn "
    "nicht (SIA 262:2025, 4.4.3.2.5).")


@dataclass(frozen=True)
class Verformungsfall:
    """Eine Durchbiegung, mit E_cm ermittelt, zu ihrer Spannweite."""

    name: str
    w: Groesse
    """Die Durchbiegung mit der Steifigkeit E_cm -- ein Betrag."""

    laenge: Groesse
    """Die Spannweite L."""

    zugseite: Zugseite = Zugseite.UNTEN
    """Welche Seite der Fall zieht -- danach richten sich rho und rho'."""

    @property
    def kennung(self) -> str:
        return kennung_aus(self.name)


@dataclass
class Fallergebnis(Fallausgang):
    """Was ein Fall ergibt -- fuer Urteil und Herleitung: w_eff gegen w_max."""

    fall: Verformungsfall


class Vergroesserungsfaktor(Prozedur):
    """
    Der Vergroesserungsfaktor der Durchbiegung in x, je gezogene Seite mit
    x-Bewehrung: unten omega_w, oben omega_w'. Er gehoert der Platte und
    rechnet immer -- als Kennzahl und fuer den Verformungsnachweis.
    """

    THEMA = T("Verformung")

    def __init__(self, querschnitt, *, kriechzahl: float = KRIECHZAHL) -> None:
        self.kriechzahl = kriechzahl
        posten = querschnitt.posten_in_richtung(Richtung.X)
        #: Je Seite ihre x-Posten: eine Lage, mit Grundbewehrung und Zulage --
        #: die x-Lage unten ist die 1. oder 2., die oben die 3. oder 4.
        self.posten_je_seite: Dict[Zugseite, List[Postenbezug]] = {
            seite: [q for q in posten if q.lage.seite is seite] for seite in UM_Y}
        basis = f"{querschnitt.id}.vergroesserung"
        self.d_omega: Dict[Zugseite, WertDef] = {
            seite: WertDef(
                id=f"{basis}.omega_w_{seite}", symbol=SYMBOL[seite], einheit=EINHEITSLOS,
                beschreibung=T("Vergrösserungsfaktor der Durchbiegung, {zug}",
                               zug=seite.beschriftung),
                referenz=REFERENZ_FAKTOR, stellen=2)
            for seite in UM_Y if self.posten_je_seite[seite]}
        #: Je Seite mit x-Bewehrung ihr Faktor, mit allen Stellen.
        self.kennzahlen: List[Kennzahl] = [
            Kennzahl(definition, T("Vergrösserungsfaktor, {zug}", zug=seite.beschriftung),
                     definition.referenz,
                     feste_stellen=True)
            for seite, definition in self.d_omega.items()]

        bezuege = [
            Eingabebezug("h", querschnitt.id_von("h")),
            Eingabebezug("b", querschnitt.id_breite(Richtung.X)),
        ]
        for q in posten:
            bezuege += q.bezuege("a_s", "z")
        super().__init__(
            basis, ausgaben=list(self.d_omega.values()), bezuege=bezuege,
            titel=T("Vergrösserungsfaktor der Durchbiegung"),
            referenz=REFERENZ_FAKTOR, abschnitt=querschnitt.abschnitt)

    def rechne(self, e: Eingaben, p: Protokoll) -> Dict[str, Groesse]:
        p.titel(T("Vergrösserungsfaktor der Durchbiegung"))
        werte = Zwischenwerte(self.id)
        phi = werte.zahl("phi", r"\varphi", self.kriechzahl, T("Kriechzahl"), stellen=2)
        p.erklaerung(
            T("Eine Durchbiegung, mit der Steifigkeit E_cm ermittelt, gilt für die ungerissene "
              "Platte. Die gerissene ist weicher, und unter Dauerlast kriecht der Beton; um wie "
              "viel beides die Durchbiegung vergrössert, schätzt der Faktor ω_w. Er hängt nur an "
              "der Platte und an der Seite, die gezogen wird: ω_w für Zug unten, ω_w′ für Zug "
              "oben.")
        )
        p.erklaerung(
            T("Ungerissen vergrössert nur das Kriechen die Durchbiegung: ω_I = 1 + φ. Für die "
              "weitgehend gerissene Platte gilt ω_II. Wie stark sie reisst, weiss man nicht genau;"
              " die wahre Durchbiegung liegt zwischen beiden, und gerechnet wird mit dem "
              "grösseren Faktor.")
        )
        p.ansatz(
            r"\omega_{II} = \frac{w}{w_c} = \frac{1 - 20 \cdot \rho'}{10 \cdot \rho^{0.7}} \cdot "
            r"\left(0.75 + 0.1 \cdot \varphi\right) \cdot \left(\frac{h}{d}\right)^{3}"
            r" \qquad \rho = \frac{A_s}{b \cdot d} \qquad \rho' = \frac{A_s'}{b \cdot d}",
            titel=T("Vergrösserungsfaktor, gerissen – allgemein"),
            referenz=REFERENZ_GERISSEN, name="Vergrösserungsfaktor der gerissenen Platte")
        p.erklaerung(
            T("Gerechnet in x, je Seite mit x-Bewehrung – einmal je Platte, nicht je Fall. ρ ist "
              "der Gehalt der gezogenen Seite, ρ′ der der Gegenseite; beide beziehen sich auf die"
              " statische Höhe d der gezogenen Seite. Die x-Bewehrung einer Seite zählt zusammen,"
              " in ihrem Schwerpunkt. Die Kriechzahl ist nach 3.1.2.6 zu wählen; die Vorgabe ist "
              "2.")
        )
        p.wert(phi, titel=T("Kriechzahl"), referenz="SIA 262:2025, 3.1.2.6")
        ungerissen = werte.zahl("omega_I", r"\omega_{I}", 1.0 + phi.groesse.si,
                                T("Vergrösserungsfaktor, ungerissen"), stellen=2)
        p.formel(ungerissen, r"1 + @phi", {"phi": phi},
                 titel=T("Vergrösserungsfaktor, ungerissen"), referenz=REFERENZ_UNGERISSEN,
                 name="Vergrösserungsfaktor der ungerissenen Platte")
        gehalte = self._bewehrungsgehalte(p, e, werte)
        h, b = e["h"], e["b"]
        ergebnis: Dict[str, Groesse] = {}
        for seite, definition in self.d_omega.items():
            _, rho, d = gehalte[seite]
            gegen = gehalte.get(seite.gegen)
            k = seite.value[0]
            rho_s = werte.zahl(f"rho_s_{k}", rf"\rho'_{{{k}}}",
                               gegen[0].groesse.si / (b.groesse.si * d.groesse.si) if gegen
                               else 0.0, stellen=5)
            if gegen:
                p.formel(rho_s, r"\frac{@A}{@b \cdot @d}", {"A": gegen[0], "b": b, "d": d},
                         titel=T("Bewehrungsgehalt der Gegenseite, {zug}", zug=seite.beschriftung),
                         referenz=REFERENZ_GERISSEN, name="Bewehrungsgehalt der Gegenseite")
            zahl = ((1.0 - 20.0 * rho_s.groesse.si) / (10.0 * rho.groesse.si ** 0.7)
                    * (0.75 + 0.1 * phi.groesse.si)
                    * (h.groesse.si / d.groesse.si) ** 3)
            gerissen = werte.zahl(f"omega_II_{k}", SYMBOL_GERISSEN[seite], zahl,
                                  T("Vergrösserungsfaktor, gerissen"), stellen=2)
            p.formel(
                gerissen,
                r"\frac{1 - 20 \cdot @rho_s}{10 \cdot @rho^{0.7}} \cdot "
                r"\left(0.75 + 0.1 \cdot @phi\right) \cdot \left(\frac{@h}{@d}\right)^{3}",
                {"rho_s": rho_s, "rho": rho, "phi": phi, "h": h, "d": d},
                titel=T("Vergrösserungsfaktor, gerissen, {zug}", zug=seite.beschriftung),
                referenz=REFERENZ_GERISSEN, name="Vergrösserungsfaktor der gerissenen Platte")
            # Ohne positives omega_II gilt (104) nicht: der Faktor bleibt, wie er
            # ist, und der Nachweis sagt es.
            omega = definition.belegen(Groesse(
                max(ungerissen.groesse.si, zahl) if zahl > 0.0 else zahl, EINHEITSLOS))
            ergebnis[definition.id] = omega.groesse
            if zahl > 0.0:
                p.formel(omega, r"\max\left(@I;\ @II\right)", {"I": ungerissen, "II": gerissen},
                         titel=T("Vergrösserungsfaktor, {zug}", zug=seite.beschriftung),
                         referenz="SIA 262:2025, 4.4.3.2.6",
                         name="Vergrösserungsfaktor der Durchbiegung")
            else:
                p.formel(omega, r"@II", {"II": gerissen},
                         titel=T("Vergrösserungsfaktor, {zug}", zug=seite.beschriftung))
        return ergebnis

    def _bewehrungsgehalte(self, p: Protokoll, e: Eingaben,
                           werte: Zwischenwerte) -> Dict[Zugseite, Tuple[Wert, Wert, Wert]]:
        """
        Je Seite mit x-Bewehrung ihr Querschnitt, ihr Bewehrungsgehalt und
        ihre statische Hoehe -- die gezogene Seite braucht Gehalt und Hoehe,
        die Gegenseite ihren Querschnitt fuer rho'. Querschnitt, Schwerpunkt
        und Hoehe der Lage schreibt
        :func:`~opencivil.querschnitt.lagenaufbau.protokoll_lage`, wie in den
        Nachweisen der Lagen: dieselbe Hoehe heisst ueberall gleich, etwa
        d_{2,x}. Bis 2026-10-18 hiess sie hier d_u.
        """
        b = e["b"]
        gehalte: Dict[Zugseite, Tuple[Wert, Wert, Wert]] = {}
        for seite, eintraege in self.posten_je_seite.items():
            if not eintraege:
                continue
            a_s, z, d = lage_aus_posten(e, eintraege)
            A, d = protokoll_lage(p, e, Zwischenwerte(f"{self.id}.{seite}"), eintraege,
                                  a_s=a_s, z=z, d=d)
            k = seite.value[0]
            r = werte.zahl(f"rho_{k}", rf"\rho_{{{k}}}", a_s / (b.groesse.si * d.groesse.si),
                           stellen=5)
            p.formel(r, r"\frac{@A}{@b \cdot @d}", {"A": A, "b": b, "d": d},
                     titel=_GEHALT[seite], name="Bewehrungsgehalt",
                     referenz=REFERENZ_GERISSEN)
            gehalte[seite] = (A, r, d)
        return gehalte


class Verformung(Teilnachweis):
    """
    Die Durchbiegung je Verformungsfall, in x -- mit dem
    Vergroesserungsfaktor der Seite, die der Fall zieht
    (:class:`Vergroesserungsfaktor`).
    """

    THEMA = T("Verformung")
    ART = "w"

    def __init__(self, querschnitt, faelle: Sequence[Verformungsfall], *,
                 faktor: Vergroesserungsfaktor, unter_zug: bool = False) -> None:
        if not faelle:
            raise ValueError(T("Der Verformungsnachweis braucht mindestens einen Fall."))
        self.querschnitt = querschnitt
        self.richtung = Richtung.X
        self.faelle = list(faelle)
        #: Ob eine Kombination die Platte zieht.
        self.unter_zug = unter_zug
        #: Die Faktoren der Seiten, die ein Fall zieht -- soweit es sie gibt.
        self.seiten = [seite for seite in UM_Y if seite in faktor.d_omega
                       and any(f.zugseite == seite for f in self.faelle)]

        basis = f"{querschnitt.id}.nachweis.verformung"
        self.d_ausnutzung = grade_je_fall(basis, self.faelle, "eff,w", T("Erfüllungsgrad "
                                                                         "Verformung"))
        super().__init__(
            basis,
            ausgaben=list(self.d_ausnutzung.values()),
            bezuege=[Eingabebezug(f"omega_{seite}", faktor.d_omega[seite].id)
                     for seite in self.seiten],
            titel=T("Verformung – {querschnitt.name}", querschnitt=querschnitt),
            abschnitt=querschnitt.abschnitt,
        )

    # -- Rechnen ------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        self._protokoll_ansatz(p)
        if self.unter_zug:
            p.hinweis(ZUG_FEHLT)
        omega = {seite: e[f"omega_{seite}"] for seite in self.seiten}
        return self.je_teil(p, self.faelle,
                            lambda fall: self._einen_fall(p, fall, omega.get(fall.zugseite)))

    def urteil_des_teils(self, fall: Verformungsfall, erg: Fallergebnis) -> NachweisUrteil:
        """Wie jedes, dazu unter der Tabelle, dass der Zug fehlt."""
        urteil = super().urteil_des_teils(fall, erg)
        return (replace(urteil, hinweis=ZUG_FEHLT)
                if self.unter_zug and erg.machbar else urteil)

    def _einen_fall(self, p: Protokoll, fall: Verformungsfall,
                    omega: Optional[Wert]) -> Fallergebnis:
        erg = Fallergebnis(fall=fall)
        p.titel(T("Verformung – {fall.name}", fall=fall), ebene=3)
        if omega is None:
            erg.begruendung = (
                T("{zug} ohne x-Bewehrung → kein Vergrösserungsfaktor, kein Nachweis.",
                  zug=fall.zugseite.beschriftung))
            p.text(erg.begruendung)
            return erg

        if omega.groesse.si <= 0.0:
            erg.begruendung = (
                T("{omega.symbol} = {omega.groesse.si:.2f}: ab ρ′ = 5 % gibt (104) keinen "
                  "positiven Faktor → kein Nachweis.", omega=omega))
            p.text(erg.begruendung)
            return erg

        werte = Zwischenwerte(f"{self.id}.{fall.kennung}")
        w = werte.laenge("w", "w", fall.w.si, T("Durchbiegung mit E_cm"))
        L = werte.wert("L", "L", fall.laenge, 2, T("Spannweite"))
        w_eff = werte.laenge("w_eff", "w_{eff}", omega.groesse.si * fall.w.si,
                             T("Einwirkung"))
        w_max = werte.laenge("w_max", "w_{max}", fall.laenge.si / GRENZE, T("Widerstand"))
        p.formel(w_eff, r"@omega \cdot @w", {"omega": omega, "w": w},
                 titel=T("Wirksame Durchbiegung, {zug}", zug=fall.zugseite.beschriftung),
                 name="Wirksame Durchbiegung", referenz=REFERENZ_FAKTOR)
        p.formel(w_max, rf"\frac{{@L}}{{{GRENZE:g}}}", {"L": L},
                 titel=T("Grenzwert der Durchbiegung"),
                 name="Grenzwert der Durchbiegung", referenz=REFERENZ_GRENZE)

        erg.ausgang = v = Vergleich(w_eff, w_max)
        erg.begruendung = (
            f"w_eff = ω_w · w = {omega.groesse.si:.2f} · {w.formatiert()} mm = "
            f"{w_eff.formatiert()} mm {'≤' if v.erfuellt else '>'} "
            f"w_max = L/{GRENZE:g} = {w_max.formatiert()} mm.")
        v.bedingung(p, T("Durchbiegung gegen Grenzwert"))
        v.zeile(p, self.d_ausnutzung[fall.name])
        return erg

    # -- Mitschrift ---------------------------------------------------------

    def _protokoll_ansatz(self, p: Protokoll) -> None:
        p.titel(T("Verformung"))
        p.erklaerung(
            T("Die Durchbiegung w ist mit der Steifigkeit E_cm ermittelt: elastisch, am "
              "ungerissenen Querschnitt. Der Faktor ω_w der gezogenen Seite rechnet Risse und "
              "Kriechen unter Dauerlast dazu; die so vergrösserte Durchbiegung hält der Nachweis "
              "gegen L/350.")
        )
        p.annahme(T("w ist mit der Steifigkeit E_cm ermittelt, also mit γ_cE = 1.0 (SIA 262:2025,"
                    " 4.2.1.16). Grenzwert w_max = L/{GRENZE:g} nach SIA 260:2013, Anhang A, "
                    "Tabelle 3: unter häufiger Last, für Funktionstüchtigkeit und Komfort. Die "
                    "Tabelle meint dort nur einen Teil der Durchbiegung, was nach dem Einbau "
                    "dazukommt oder was die veränderlichen Lasten bewirken; gehalten wird die "
                    "ganze samt Kriechen, das liegt sicher. Welches Kriterium gilt, legt das "
                    "Projekt fest (SIA 262:2025, 4.4.3.2.1).", GRENZE=GRENZE))
