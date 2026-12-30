"""
opencivil/verbindungen/arten/koecher.py -- eine Stütze aus Beton, eingespannt in einem Köcher.

VERANTWORTUNG:
Eine vorgefertigte Stütze steckt in einem Becher aus Beton und ist darin
vergossen. Er steht auf der Fundamentplatte. Das Gleichgewicht darin steht in
:mod:`~opencivil.verbindungen.koecher`, die Nachweise in
:mod:`~opencivil.verbindungen.nachweise_koecher`.

DIE KRÄFTE:
N, V und M gelten am oberen Rand des Köchers. V und M drehen im gleichen Sinn,
ohne Rücksicht auf ihre Vorzeichen. N ist als Druck negativ.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Der Verguss trägt wie eine Mörtelfuge 0.6 · f_cd. Die Normalkraft geht ganz
durch den Fuss der Stütze, auch bei rauer Schalung.

EINHEITEN:
SI-Basis; die Vorgaben in mm.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from types import SimpleNamespace
from typing import Any, Callable, List, Mapping, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import EINHEITSLOS, MM
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.verbindungen.arten import koecher_bild
from opencivil.verbindungen.arten.druck import TOLERANZ, feld_mm
from opencivil.verbindungen.arten.konsole import LICHT_AB, REFERENZ_ABSTAND
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindung, Verbindungsbefund
from opencivil.verbindungen.koecher import Koecher, Schalung, gleichgewicht
from opencivil.verbindungen.mittel import unterlage
from opencivil.verbindungen.nachweise_koecher import NACHWEISE
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.stabwerk import K_SCHIEF
from opencivil.verbindungen.zeichnung import Sicht


def _stuetze() -> List[Feld]:
    return [feld_mm("h", "h", T("Höhe der Stütze, in der Richtung der Querkraft"), T("Höhe der Stütze"), 10,
                    T("In der Richtung von V")),
            feld_mm("b", "b", T("Breite der Stütze, quer zur Querkraft"), T("Breite der Stütze"), 10,
                    T("Quer zu V"))]


def _koecher() -> List[Feld]:
    return [feld_mm("t", "t", T("Wie tief die Stütze im Köcher steckt"), T("Tiefe"), 50,
                    T("Vom oberen Rand bis zum Fuss der Stütze")),
            feld_mm("d_w", "d_w", T("Dicke der Wände des Köchers"), T("Wanddicke"), 10,
                    T("Auf allen vier Seiten gleich; üblich sind mindestens 200 mm")),
            *unterlage.moertelfelder(T("Rund um die Stütze gleich, üblich sind 50 bis 100 mm"))]


def _ringe(schalung: Schalung) -> List[Feld]:
    felder = [Feld("n_o", "n_o", EINHEITSLOS, T("Liegende Ringe im oberen Drittel"), 0,
                   beschriftung=T("Ringe oben"), schritt=1,
                   hinweis=T("Geschlossen, aussen in den Wänden; innere zählen nicht"))]
    if schalung is Schalung.GLATT:
        felder.append(Feld("n_u", "n_u", EINHEITSLOS, T("Liegende Ringe im unteren Drittel"), 0,
                           beschriftung=T("Ringe unten"), schritt=1, hinweis=T("Nur bei glatter Schalung nötig")))
    return felder + [
        feld_mm("D_r", r"\varnothing_r", T("Durchmesser der Ringe"), T("Durchmesser"), 2),
        feld_mm("c", "c", T("Überdeckung der Ringe, aussen und oben"), T("Überdeckung"), 5)]


def _senkrecht() -> List[Feld]:
    return [Feld("n_v", "n_v", EINHEITSLOS, T("Senkrechte Stäbe des Köchers auf der gezogenen Seite"), 0,
                 beschriftung=T("Stäbe je Seite"), schritt=1,
                 hinweis=T("In der Querwand und ihren Ecken; auf der anderen Seite stehen gleich viele")),
            feld_mm("D_v", r"\varnothing_v", T("Durchmesser der senkrechten Stäbe"), T("Durchmesser"), 2)]


VORGABEN = (Gruppe(T("Stütze im Köcher"), _stuetze), Gruppe(T("Köcher und Verguss"), _koecher),
            Gruppe(T("Liegende Ringe"), _ringe, nach=("schalung",)), Gruppe(T("Senkrechte Stäbe"), _senkrecht))


@dataclass(frozen=True)
class Form:
    """Der Köcher und seine Masse in m."""

    koecher: Koecher

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        schalung = SimpleNamespace(**wahlen).schalung
        return cls(Koecher(
            **{k: zahl(k) for k in ("h", "b", "t", "d_w", "t_m", "D_r", "c", "D_v")}, schalung=schalung,
            n_o=round(zahl("n_o")), n_v=round(zahl("n_v")),
            n_u=round(zahl("n_u")) if schalung is Schalung.GLATT else 0))

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        k, mm, saetze = self.koecher, 1e3, []
        dick = 2.0 * (k.c + k.D_r) + k.D_v
        if k.d_w < dick - TOLERANZ:
            saetze.append(T("Die Wand ist zu dünn für ihre Stäbe: d_w muss mindestens {ab:.0f} mm sein.",
                            ab=dick * mm))
        if k.ringabstand(max(k.n_o, k.n_u)) <= k.D_r + TOLERANZ:
            saetze.append(T("Die Ringe haben in einem Drittel der Tiefe keinen Platz: t muss mehr als {ab:.0f} mm "
                            "sein.", ab=3.0 * (k.c + max(k.n_o, k.n_u) * k.D_r) * mm))
        return saetze

    def hinweise(self) -> List[str]:
        k = self.koecher
        licht, ab = k.ringabstand(max(k.n_o, k.n_u)) - k.D_r, max(LICHT_AB, k.D_r)
        if licht >= ab - TOLERANZ:
            return []
        return [T("Die Ringe liegen dicht: zwischen ihnen sind {ist:.0f} mm frei, es sollen mindestens {ab:.0f} mm "
                  "sein ({stelle}).", ist=licht * 1e3, ab=ab * 1e3, stelle=normstelle(REFERENZ_ABSTAND))]

    def nicht_geprueft(self) -> Sequence[str]:
        k = self.koecher
        return (T("Die Stütze selbst. Im Köcher ist ihre Querkraft viel grösser als darüber: so gross wie die Kraft, "
                  "mit der sie unten gegen die Wand drückt."),
                T("Das Durchstanzen der Fundamentplatte: bei glatter Schalung vom Fuss der Stütze aus.") if k.glatt
                else T("Das Durchstanzen der Fundamentplatte: bei rauer Schalung vom Köcher aus. Und wie die Stäbe der "
                       "Stütze ihren Zug über den Verguss an die senkrechten Stäbe des Köchers geben."),
                T("Die Verankerung der Ringe und der senkrechten Stäbe, und wo Stäbe abgebogen sind, der Beton in "
                  "der Biegung."),
                T("Ein Moment quer dazu zur gleichen Zeit."),
                T("Die Zeit vor dem Verguss, wenn die Stütze nur auf Keilen steht."),
                T("Die Rissbreite, das Fundament und der Baugrund."),
                T("Ermüdung, Erdbeben und Brand."))

    def zeichnung(self) -> List[Sicht]:
        """Schnitt und Grundriss."""
        return koecher_bild.bild(self.koecher)

    def raumbild(self) -> Raumbild:
        return koecher_bild.raum(self.koecher)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "stuetze": {
        "zeilen": [
            [T("Stütze"), T("vorgefertigt, rechteckig. Die Höhe liegt in der Richtung, in der sie sich neigt")],
            [T("Beton"), T("der des Köchers. Der Beton der Stütze ist mindestens so fest")],
        ],
    },
    "koecher": {
        "zeilen": [
            [T("Schalung"), T("rau heisst verzahnt, an der Stütze und am Köcher. Dann reicht eine kleinere Tiefe, "
                              "und unten braucht es keine Ringe")],
            [T("Tiefe"), T("sie zählt am meisten: doppelt so tief, und die Kräfte im Köcher sind halb so gross")],
            [T("Mörtelfuge"), T("der Verguss, Beton oder Mörtel, rund um die Stütze und unter ihr. Er trägt hier "
                                "nur 60 % seiner Festigkeit")],
        ],
    },
    "ringe": {
        "zeilen": [
            [T("Ringe"), T("sie bringen die Kraft der Stütze in die Längswände, und in der Querwand halten sie "
                           "deren Biegung")],
            [T("Lage"), T("oben und unten je in einem Drittel der Tiefe, gleichmässig verteilt")],
        ],
    },
    "senkrecht": {
        "zeilen": [
            [T("Stäbe"), T("sie halten den Köcher auf der Fundamentplatte. Gezählt sind die auf einer Seite: in "
                           "der Querwand und ihren Ecken")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination die Bemessungswerte am oberen Rand des Köchers")],
            ["V", T("die Querkraft der Stütze")],
            ["N", T("Druck negativ. Je weniger Druck, desto tiefer muss sie stecken")],
            ["M", T("das Moment der Stütze; auf welche Seite, ist gleich")],
        ],
    },
}


class Koecherfuss(Verbindung):
    """Eine Stütze in einem Köcher -- ``stoffe`` je Rolle: ``beton`` und ``betonstahl``."""

    WAS = T("Köcher")
    HILFE = HILFE
    VORGABEN = VORGABEN
    FORM = Form
    WAHLEN = ("schalung",)
    NACHWEISE = NACHWEISE
    MASSE = ("h", "b", "t", "d_w", "t_m", "n_o", "D_r")
    NIMMT = ("V", "N", "M")
    KRAEFTE = (
        Kraftspalte(Mathe(r"V_{Ed}\ [\mathrm{kN}]"), lambda w: w.V),
        Kraftspalte(Mathe(r"M_{Ed}\ [\mathrm{kNm}]"), lambda w: w.M),
        Kraftspalte(Mathe(r"H_o\ [\mathrm{kN}]"), lambda w: w.H_o),
        Kraftspalte(Mathe(r"H_u\ [\mathrm{kN}]"), lambda w: w.H_u),
        Kraftspalte(Mathe(r"Z_v\ [\mathrm{kN}]"), lambda w: w.Z_v),
    )

    schalung: Schalung

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        f_cd = e.g("f_cd_beton").si
        k = b.bausteine = replace(f.koecher, f_m=unterlage.tragfaehig(e), f_cd=f_cd, f_c=K_SCHIEF * f_cd)
        b.wirkungen = {x.kennung: gleichgewicht(k, -x.N.si, x.V.si, x.M.si) for x in self.kombinationen}
        b.hinweise = f.hinweise()

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        k: Koecher = b.form.koecher
        masse = dict(h=k.h * 1e3, b=k.b * 1e3, t=k.t * 1e3, d_w=k.d_w * 1e3)
        p.text(T("Eine Stütze {h:.0f} × {b:.0f} mm steckt {t:.0f} mm tief in einem Köcher mit glatten Flächen und "
                 "Wänden von {d_w:.0f} mm. N, V und M gelten an seinem oberen Rand.", **masse) if k.glatt else
               T("Eine Stütze {h:.0f} × {b:.0f} mm steckt {t:.0f} mm tief in einem Köcher mit rauen Flächen und "
                 "Wänden von {d_w:.0f} mm. N, V und M gelten an seinem oberen Rand.", **masse))
        p.annahme(T("M und V drehen die Stütze im gleichen Sinn, auch wo ihre Vorzeichen es anders sagen."))
        p.annahme(T("Die Normalkraft geht ganz durch den Fuss der Stütze. Dass sie den Köcher niederdrückt, zählt "
                    "bei seinen Stäben nicht."))
        p.annahme(T("Der Beton der Stütze ist mindestens so fest wie der des Köchers."))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        k = b.bausteine
        masse = dict(h=zahlformel("t/3", k.h_o, MM, 0), z=zahlformel("z", k.z, MM, 0))
        return [T("Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten ebenso auf der anderen Seite: "
                  "die zwei Kräfte liegen {z} auseinander.", **masse) if k.glatt else
                T("Oben drückt die Stütze auf {h} Höhe gegen die Wand, unten geht die Kraft am Fuss in die "
                  "Platte: die zwei liegen {z} auseinander.", **masse)]
