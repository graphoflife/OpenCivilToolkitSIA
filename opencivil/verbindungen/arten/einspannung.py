"""
opencivil/verbindungen/arten/einspannung.py -- eine Stahlstütze, im Beton eingespannt.

VERANTWORTUNG:
Der Stützenfuss (:mod:`.stuetzenfuss`) mit Ankern beidseits der Stütze: er
trägt Druck oder Zug, eine Querkraft längs des Stegs und ein Moment um die
starke Achse. Platte, Mörtel, Beton, Knagge und Reibung sind dieselben; dazu
kommen die Anker und ihre Hebelarme. Wie sich N und M auf Druck und Zug
verteilen, sagt :mod:`opencivil.verbindungen.einspannung`.

DIE KRÄFTE:
N, V und M gelten an der Unterkante der Fussplatte. Eine Knagge gibt V um z_K
tiefer ab: V · z_K kommt zum Moment dazu, ohne Rücksicht auf die Vorzeichen.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die Anker stehen ausserhalb des Flanschs und nicht breiter als er, mit den
Mindestabständen einer Schraube (SIA 263:2013, Tabelle 17) zum Rand der Platte,
und mit einem Durchmesser Platz neben der Naht. Die Platte trägt auf der
Zugseite höchstens auf der Breite des Flanschs.

EINHEITEN:
SI-Basis; die Masse der Profile kommen in mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import EINHEITSLOS, KN, MM
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen import hilfe, nachweise_einspannung
from opencivil.verbindungen.arten import einspannung_bild, stuetzenfuss
from opencivil.verbindungen.arten.stuetzenfuss import TOLERANZ, Druckweg, Querrichtung, Stuetzenfuss
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindungskombination
from opencivil.verbindungen.einspannung import Einspannung, Einspannwirkung, druck_und_zug
from opencivil.verbindungen.legende import massgebende
from opencivil.verbindungen.mittel import anker
from opencivil.verbindungen.mittel.anker import Ankerreihe, Verankerung
from opencivil.verbindungen.mittel.schraube import TABELLE_17, Festigkeitsklasse, Schraubengroesse
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.zeichnung import Sicht


# ===========================================================================
# Die Vorgaben
# ===========================================================================


def _anker(verankerung: Verankerung) -> List[Feld]:
    felder = [
        Feld("n_A", "n_A", EINHEITSLOS, T("Anker je Seite der Stütze"), 0, beschriftung=T("Anker je Seite"),
             schritt=1, hinweis=T("Auf der anderen Seite stehen gleich viele")),
        Feld("p_A", "p_A", MM, T("Abstand der Anker untereinander, längs des Flanschs"), 0, TABELLE_17,
             beschriftung=T("Abstand der Anker"), schritt=10, hinweis=T("Längs des Flanschs")),
        Feld("e_A", "e_A", MM, T("Abstand der Anker vom Rand der Platte, in der Richtung des Stegs"), 0,
             TABELLE_17, beschriftung=T("Abstand vom Rand"), schritt=5,
             hinweis=T("In der Richtung des Stegs"))]
    if verankerung is Verankerung.STOSS:
        felder += [
            Feld("D_A", r"\varnothing_A", MM, T("Durchmesser des gerippten Stabs"), 0,
                 beschriftung=T("Durchmesser"), schritt=2, hinweis=T("Unter dem Gewinde, mindestens so dick wie dieses")),
            Feld("l_v", "l_v", MM, T("Länge der Anker im Beton, gerade"), 0, anker.REFERENZ_STOSS,
                 beschriftung=T("Länge im Beton"), schritt=50,
                 hinweis=T("Ab der Oberfläche, neben der Bewehrung des Fundaments; ein Haken zählt nicht")),
            Feld("s_A", "s_A", MM, T("Lichter Abstand der Anker zu den Stäben im Fundament"), 0,
                 anker.REFERENZ_AUSEINANDER, beschriftung=T("Abstand zur Bewehrung"), schritt=10,
                 hinweis=T("Null, wo sie sich berühren; über 50 mm oder 4 · Ø wird der Stoss länger"))]
    if verankerung is Verankerung.PRODUKT:
        felder.append(Feld(
            "N_A", "N_{Rd,A}", KN, T("Zugwiderstand je Anker nach Datenblatt"), 1, "nach Vorgabe",
            beschriftung=T("Widerstand je Anker"), schritt=10,
            hinweis=T("Als Bemessungswert, für Stahl und Beton, mit diesen Abständen und Rändern")))
    return felder


VORGABEN = (
    stuetzenfuss.VORGABEN[0],
    Gruppe(T("Anker", zusammenhang="fuss"), _anker, nach=("verankerung",)),
    *stuetzenfuss.VORGABEN[1:],
)


# ===========================================================================
# Die Form
# ===========================================================================


@dataclass(frozen=True)
class Form(stuetzenfuss.Form):
    """Der Fuss mit seinen Ankern, Masse in m."""

    anker: Optional[Ankerreihe] = None

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        w = SimpleNamespace(**wahlen)
        weitere = {Verankerung.STOSS: ("D", "l_v", "s")}.get(w.verankerung, ())
        felder = {"D": "D_A", "l_v": "l_v", "s": "s_A"}
        reihe = Ankerreihe(
            groesse=w.groesse, verankerung=w.verankerung, n=round(zahl("n_A")), klasse=w.klasse,
            e=zahl("e_A"), p=zahl("p_A"), **{k: zahl(felder[k]) for k in weitere})
        return replace(super().aus({**wahlen, "richtung": Querrichtung.STEG}, zahl), anker=reihe)

    @property
    def z_t(self) -> float:
        return self.h_p / 2.0 - self.anker.e

    @property
    def m(self) -> float:
        return self.z_t - self.mm("h") / 2.0

    @property
    def c_x(self) -> float:
        return self.L / 2.0 - self.z_t - self.anker.D / 2.0

    @property
    def c_y(self) -> float:
        return (self.B - self.anker.breite - self.anker.D) / 2.0

    @property
    def b_t(self) -> float:
        """Wie breit die Platte am Flansch trägt: je Anker unter 45°, höchstens der Flansch."""
        a, m = self.anker, self.m
        return min(self.mm("b"), (a.n - 1) * min(a.p, a.d + 2.0 * m)
                   + 2.0 * min(a.d / 2.0 + m, (self.b_p - a.breite) / 2.0))

    # -- Ob sie geht --------------------------------------------------------

    def zu_nah(self) -> Dict[str, float]:
        """Je Abstand der Anker, der kleiner ist als erlaubt, sein Mindestmass."""
        ab = self.anker.groesse.mindest
        mass = {"p_A": (self.anker.p, ab.p * 1e-3), "e_A": (self.anker.e, ab.e_1 * 1e-3)}
        return {k: m for k, (ist, m) in mass.items() if ist < m - TOLERANZ}

    def pruefen(self) -> List[str]:
        saetze, a, mm = super().pruefen(), self.anker, 1e3
        saetze += [T("Die Anker stehen zu nah: {zeichen} muss für {groesse} mindestens {ab:.0f} mm "
                     "sein ({stelle}).", zeichen=k, groesse=a.groesse.value, ab=ab * mm,
                     stelle=normstelle(TABELLE_17)) for k, ab in self.zu_nah().items()]
        platz = a.d + self.a * math.sqrt(2.0)
        if self.m < platz - TOLERANZ:
            saetze.append(T("Zwischen Flansch und Ankern ist zu wenig Platz: e_A darf höchstens "
                            "{bis:.0f} mm sein, oder die Platte wird länger.",
                            bis=max(0.0, math.floor((a.e + self.m - platz) * mm + 1e-6))))
        rand = a.groesse.mindest.e_2 * 1e-3
        if a.breite > self.mm("b") + TOLERANZ:
            saetze.append(T("Die Anker stehen breiter als der Flansch: bei {n} je Seite darf p_A höchstens "
                            "{bis:.0f} mm sein.", n=a.n, bis=math.floor(self.mm("b") * mm / (a.n - 1) + 1e-6)))
        elif (self.b_p - a.breite) / 2.0 < rand - TOLERANZ:
            saetze.append(T("Die Anker stehen zu nah am Rand der Platte: b_p muss mindestens {ab:.0f} "
                            "mm sein.", ab=(a.breite + 2.0 * rand) * mm))
        if self.knagge is not None:
            halb = self.knagge.masse["h"] * 0.5e-3 + self.a_K * math.sqrt(2.0)
            if halb > self.z_t - a.d / 2.0 + TOLERANZ:
                saetze.append(T("Die Knagge {profil} stösst an die Anker.", profil=self.knagge.name))
        return saetze + (self._stab_pruefen() if a.verankerung is Verankerung.STOSS else [])

    def _stab_pruefen(self) -> List[str]:
        a, mm = self.anker, 1e3
        saetze = []
        if a.D < a.d - TOLERANZ:
            saetze.append(T("Ein Gewinde {groesse} passt nicht auf einen Stab ⌀{D:.0f}: er muss "
                            "mindestens so dick sein.", groesse=a.groesse.value, D=a.D * mm))
        if a.p <= 2.0 * a.D + TOLERANZ:
            saetze.append(T("Neben den Ankern bleibt kein Platz für die Stäbe des Fundaments: p_A muss "
                            "mehr als {ab:.0f} mm sein.", ab=2.0 * a.D * mm))
        if a.l_v >= self.H - TOLERANZ:
            saetze.append(T("Die Anker gehen durch den ganzen Beton: l_v muss weniger als {bis:.0f} mm "
                            "sein.", bis=self.H * mm))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        im_beton = {
            Verankerung.STOSS: (
                T("Die Querbewehrung am Stoss der Anker ({stelle}), und wie das Fundament ihren Zug "
                  "weiterträgt.", stelle=normstelle(anker.REFERENZ_QUER)),),
            Verankerung.PRODUKT: (
                T("Ob der Widerstand aus dem Datenblatt für diese Abstände, Ränder und diesen Beton gilt."),),
            Verankerung.KOPF: ()}[self.anker.verankerung]
        return (T("Ein Moment um die schwache Achse und eine Querkraft längs der Flansche."),
                *im_beton,
                T("Wie weit sich der Fuss verdreht: ganz starr ist er nie."),
                *self.auch_nicht_geprueft())

    def zeichnung(self) -> List[Sicht]:
        return einspannung_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return einspannung_bild.raum(self)


# ===========================================================================
# Das Bauteil
# ===========================================================================


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "platte": {
        "zeilen": [
            [T("Länge"), T("in der Richtung des Stegs. Je länger, desto weiter aussen stehen die "
                           "Anker und desto weniger ziehen sie – aber desto mehr biegt sich die "
                           "Platte")],
            [T("Dicke"), T("sie muss zwei Dinge halten: den Druck neben dem einen Flansch und den "
                           "Zug der Anker neben dem anderen")],
        ],
    },
    "anker": {
        "zeilen": [
            [T("Gerippter Stab"), T("ein Betonstahl mit Gewinde, der gerade im Fundament steckt und "
                                    "neben einem Stab der Bewehrung liegt. Er braucht viel Tiefe: "
                                    "der Stahl muss fliessen, bevor er aus dem Beton reisst")],
            [T("Nach Datenblatt"), T("für ein Produkt. Sein Widerstand gilt für Stahl und Beton "
                                     "zusammen und hängt an Abständen und Rändern")],
            [T("Ankerschraube"), T("geprüft ist nur ihr Gewinde. Was sie im Beton hält, bleibt "
                                   "offen: SIA 262 und SIA 263 sagen es nicht")],
            [T("Wo"), T("ausserhalb des Flanschs und nicht breiter als er: nur so trägt die Platte "
                        "ihren Zug zur Stütze")],
        ],
    },
    "beton": hilfe.FUSS_BETON,
    "vom_knoten": hilfe.FUSS_VOM_KNOTEN,
    "schub": {
        "zeilen": [
            *hilfe.FUSS_SCHUB,
            [T("Moment"), T("die Knagge gibt V tiefer ab, als es ankommt: was daraus entsteht, "
                            "kommt zu M dazu")],
            [T("Anker"), T("sie halten nur Zug, nie V")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte an der Unterkante der Fussplatte")],
            ["V", T("die Querkraft längs des Stegs; ihr Vorzeichen spielt keine Rolle")],
            ["N", T("die Normalkraft, Druck ist negativ. Der kleinste Druck gibt oft den grössten "
                    "Zug in den Ankern: es braucht auch diese Kombination")],
            ["M", T("das Moment um die starke Achse; sein Vorzeichen spielt keine Rolle, weil auf "
                    "beiden Seiten gleich viele Anker stehen")],
        ],
    },
}


class Eingespannt(Stuetzenfuss):
    """Eine eingespannte Stütze -- ``stoffe`` wie beim Stützenfuss, dazu ``betonstahl`` für gerippte Stäbe."""

    WAS = T("Eingespannter Stützenfuss")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("stuetze", "schub", "knagge", "verankerung", "groesse", "klasse")
    NACHWEISE = nachweise_einspannung.NACHWEISE
    MASSE = ("h_p", "b_p", "t", "a", "n_A", "e_A", "l_v", "N_A", "l_K")
    NIMMT = ("V", "N", "M")
    KRAEFTE = (
        Kraftspalte(Mathe(r"N_{Ed}\ [\mathrm{kN}]"), lambda w: w.N),
        Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.V),
        Kraftspalte(T("M unter der Platte [kNm]"), lambda w: w.M_ges, 2),
        Kraftspalte(T("C am Flansch [kN]"), lambda w: w.C),
        Kraftspalte(T("T der Anker [kN]"), lambda w: w.T),
    )

    richtung = Querrichtung.STEG
    druckweg = Druckweg.NAHT

    verankerung: Verankerung
    groesse: Schraubengroesse
    klasse: Festigkeitsklasse
    datenblatt: str

    def bausteine(self, f: Form, teile: Dict[str, Any]) -> Einspannung:
        a = teile["aufstand"]
        return Einspannung(**teile, anker=f.anker, z_c=(a.l_s + a.d_f) / 2.0, z_t=f.z_t, m=f.m,
                           b_t=f.b_t, c_x=f.c_x, c_y=f.c_y)

    def _wirkung(self, f: Form, fuss: Einspannung, k: Verbindungskombination) -> Einspannwirkung:
        N, V, M_K = super()._wirkung(f, fuss, k)
        M_Ed = abs(k.M.si)
        C, zug = druck_und_zug(-N, M_Ed + M_K, fuss.z_c, fuss.z_t)
        return Einspannwirkung(N, V, M_K, M_Ed, C, zug)

    def _hinweise(self, f: Form) -> List[str]:
        saetze = super()._hinweise(f)
        if self.verankerung is Verankerung.PRODUKT and not self.datenblatt.strip():
            saetze.append(T("Zum Widerstand der Anker fehlt noch, woher er kommt."))
        return saetze

    # -- Die Herleitung -----------------------------------------------------

    def lage(self, f: Form, masse: Dict[str, Any]) -> str:
        return T("{stuetze} auf einer Fussplatte {h_p:.0f} × {b_p:.0f} × {t:.0f} mm, auf {t_m:.0f} "
                 "mm Mörtel, mit {n} Ankern {groesse} auf jeder Seite. N, V und M gelten an der "
                 "Unterkante der Platte, V längs des Stegs und M um die starke Achse.", n=f.anker.n,
                 groesse=f.anker.groesse.value, **masse)

    def _flaeche_schreiben(self, f: Form, fuss: Einspannung, e: Eingaben, p: Protokoll,
                           w: Zwischenwerte) -> None:
        """Der Streifen unter einem Flansch, die Hebelarme und wie die Platte die Anker hält."""
        masse = self._flansch_schreiben(f, fuss, e, p, w)
        z_c = w.laenge("z_c", "z_c", fuss.z_c)
        p.formel(z_c, r"\frac{@h}{2} + \min\left[@c;\ \frac{@p - @h}{2}\right] - \frac{@d}{2}",
                 {"h": masse["h"], "c": masse["c"], "p": e["h_p"], "d": masse["d_f"]},
                 titel=T("Von der Achse der Stütze zur Mitte des Drucks"), referenz="nach Vorgabe",
                 name="Hebelarm des Drucks unter einem Flansch")
        z_t = w.laenge("z_t", "z_t", fuss.z_t)
        p.formel(z_t, r"\frac{@p}{2} - @e", {"p": e["h_p"], "e": e["e_A"]},
                 titel=T("Von der Achse der Stütze zu den Ankern"), name="Hebelarm der Anker")
        p.annahme(T("N und M gehen als Kräftepaar in den Beton: Druck unter einem Flansch, Zug in den "
                    "Ankern der anderen Seite. Was unter dem Steg drückt, zählt nicht."))
        m = w.laenge("m", "m", fuss.m)
        p.formel(m, r"@z - \frac{@h}{2}", {"z": z_t, "h": masse["h"]},
                 titel=T("Vom Flansch zu den Ankern: so weit kragt die Platte aus"),
                 name="Auskragung einer Fussplatte bis zu den Ankern")
        d = w.laenge("d_A", "d", f.anker.d, stellen=0)
        p.formel(w.laenge("b_t", "b_t", fuss.b_t),
                 r"\min\left[@b;\ \left(@n - 1\right) \cdot \min\left[@p;\ @d + 2 \cdot @m\right] + "
                 r"2 \cdot \min\left[\frac{@d}{2} + @m;\ \frac{@B - \left(@n - 1\right) \cdot @p}{2}"
                 r"\right]\right]",
                 {"b": w.laenge("b", "b", f.mm("b")), "n": e["n_A"], "p": e["p_A"], "d": d, "m": m,
                  "B": e["b_p"]},
                 titel=T("Breite der Platte, die den Zug zum Flansch trägt: je Anker unter 45°"),
                 referenz="nach Vorgabe", name="Mittragende Breite einer Fussplatte neben Ankern")
        p.annahme(T("Die Platte hält die Anker allein, als Kragarm ab dem Flansch. Ihr Rand muss sich "
                    "dafür nicht abstützen: darum keine Hebelkräfte in den Ankern."))
        self._anker_schreiben(p)

    def _anker_schreiben(self, p: Protokoll) -> None:
        if self.verankerung is Verankerung.STOSS:
            p.annahme(T("Die Anker sind gerippte Stäbe aus {stahl} mit geschnittenem Gewinde. Verankert "
                        "wird ihre Fliessgrenze, nicht nur der Zug, der wirkt: der Stahl gibt so vor dem "
                        "Beton nach ({stelle}).", stahl=self.stoffe["betonstahl"].name,
                        stelle=normstelle(anker.REFERENZ_FLIESSEN)))
        elif self.verankerung is Verankerung.PRODUKT and self.datenblatt.strip():
            p.text(T("Widerstand der Anker nach: {quelle}.", quelle=self.datenblatt.strip()))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        fuss = b.bausteine
        saetze = [T("Hervorgehoben sind die Streifen, die unter den Flanschen drücken: jeder trägt {C}.",
                    C=zahlformel("C_{Rd}", fuss.C_Rd, KN, 0))]
        groesste = massgebende(self, b, lambda w: w.T)
        if groesste is not None and groesste[1].T > 0.0:
            name, s = groesste
            saetze.append(T("Am meisten Zug bekommen die Anker in «{name}»: {T_Ed} auf einer Seite, "
                            "{F} je Anker.", name=name, T_Ed=zahlformel("T_{Ed}", s.T, KN, 0),
                            F=zahlformel("F_{t,Ed}", fuss.je_anker(s.T), KN, 0)))
        return saetze
