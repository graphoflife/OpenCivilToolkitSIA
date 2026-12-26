"""
opencivil/nachweis/spannungsbegrenzung.py -- Stahlspannung unter Gebrauchslasten.

VERANTWORTUNG:
Bestimmt je Lastfall die Stahlspannung im gerissenen Querschnitt und haelt sie
gegen eine Grenze. Zwei Nachweise teilen sich diese Rechnung:

* **Gegen Fliessen**, unter *haeufiger* Einwirkung: ``sigma_s <= f_yd - 80
  N/mm²`` (SIA 262:2025, Tabelle 17). Nur bei erhoehter und hoher
  Anforderung -- bei normaler steht in der Tabelle ein Strich.
* **Aus der Rissbreite**, unter *quasi-staendiger* Einwirkung:
  ``sigma_s <= sigma_s,adm``, dieselbe zulaessige Spannung wie bei der
  Zwaengung -- ``f_yk`` bei normaler Anforderung, die Wurzelformel mit
  ``w_nom`` bei erhoehter und hoher. Immer gefuehrt.

EINE KLASSE, ZWEI GRENZEN:
Die Rechnung ist in beiden Faellen dieselbe: derselbe Loeser, dieselbe
Fallschleife, dieselbe groesste Zugdehnung. Verschieden ist allein die
Grenze -- ihre Zahl, die Eingaben, aus denen sie entsteht, und ihr Absatz in
der Herleitung. Die drei gehoeren zusammen und stehen darum in einer Klasse,
die dem Nachweis mitgegeben wird
(:class:`~opencivil.nachweis.spannungsgrenzen.Spannungsgrenze`, mit den
Stellen in ihrem eigenen Modul). Zwei Klassen mit kopiertem Kern waeren genau
die Fehlerklasse, vor der ``zustand2.py`` warnt: zwei Nachweise, die fuer
denselben Querschnitt verschiedene sigma_s melden.

EINE KLASSE, ZWEI GEOMETRIEN:
Dasselbe gilt fuer die Platte und den gezeichneten Querschnitt. Gemessen
wird an **Stellen** -- bei der Platte an ihren Lagen, beim gezeichneten
Querschnitt an jedem Stab --, und was der Nachweis von der Geometrie wissen
muss, sagt ihm ein schmaler Anschluss (:class:`Stahlspannungsort`): die
Ebene je Fall, die Stellen, die Grenze aus der Rissbreite und die Absaetze,
die nur die Geometrie schreiben kann. Welche Stelle massgebend ist, wie
verglichen und geurteilt wird, steht einmal, hier. Bis 2026-10-17 stand der
gezeichnete Querschnitt in einer Abschrift dieser Klasse daneben, mit
kopiertem Urteil und kopiertem Vergleich.

WIE DIE SPANNUNG ENTSTEHT:
Ueber :mod:`opencivil.nachweis.querschnittsloeser`: gesucht wird die
Dehnungsebene, die ``M_Ed`` und ``N_Ed`` des Lastfalls im Gleichgewicht
haelt -- am gezeichneten Querschnitt mit gedrehter Nulllinie
(:mod:`opencivil.nachweis.gebrauchsebene`). Der Beton nimmt keinen Zug auf.
Womit gerechnet wird, waehlt das Kapitel
(:class:`~opencivil.querschnitt.gesetzwahl.Rechenwahl`): die Kriechzahl, den
Wertesatz und die Rechenart. Die Vorgabe ist **praezise** -- die Parabel
mit dem wirksamen Modul ``E_cm/(1+phi)`` -- mit den **charakteristischen**
Festigkeiten: der Stahl fliesst bei ``f_yk``, der Beton traegt hoechstens
``f_ck``. Bis 2026-11-25 war es «elastisch», der Beton linear mit demselben
Modul; der Benutzer hat diese Rechenart gestrichen
(:mod:`opencivil.querschnitt.gesetzwahl`).

Die gedrueckte Bewehrung wirkt mit, wie im Querschnitt -- nur in der
Rechenart «Handrechnung» nicht. Gemessen wird an der am staerksten
gezogenen Stelle. (Bis 2026-10-09 stand hier, nur gezogene Bewehrung zaehle;
gerechnet wurde aber schon damals mit beiden.)

WENN DER STAHL FLIESST:
Auf dem Plateau bleibt die Spannung bei ``f_yk`` stehen. Bei normaler
Anforderung ist aber gerade ``f_yk`` die Grenze -- ein fliessender Stahl
haette dann ``sigma_s = sigma_s,adm`` und stuende mit Erfuellungsgrad 1.00
als «erfuellt» in der Tabelle. Darum wird an der **Dehnung** gemessen::

    alpha = sigma_s,adm / (E_s * eps_s)

Solange der Stahl elastisch bleibt, ist ``E_s * eps_s`` genau ``sigma_s``, und
das ist der uebliche Spannungsvergleich, Bit fuer Bit. Fliesst er, waechst die
Dehnung weiter, waehrend die Spannung stehen bleibt: der Nachweis faellt
durch, und zwar um so deutlicher, je weiter die Bewehrung ueber die Grenze
gedehnt ist. Das braucht auch die Bewehrungssuche -- ein Erfuellungsgrad, der
auf dem Plateau festsitzt, zeigt ihr keine Richtung.

WAS IN DER MITSCHRIFT STEHT:
Der **Ablauf** der Suche (aus :func:`querschnittsloeser.protokoll_verfahren`),
die Festlegungen dahinter -- Kriechzahl, Werkstoffgesetze, Grenze --, dann je
Fall die gefundene Ebene und die **Probe**: mit diesem ``eps_m`` und ``chi``
entstehen genau ``N_Ed`` und ``M_Ed``. Die einzelnen Halbierungen stehen nicht
da; sie sind kein Rechenschritt, sondern der Weg zu einem, und belegt wird der
durch die Probe.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Optional, Protocol, Sequence, Tuple, Type

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.nachweis import (
    Fallausgang, Fallbefund, NachweisUrteil, Teilnachweis, Vergleich, grade_je_fall,
)
from opencivil.core.einheiten import KN, KNM, N_PRO_MM2, Groesse, glatt
from opencivil.core.latex import angabe, bedingung, vergleich
from opencivil.core.protokoll import Abschnitt, Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Wert, kennung_aus
from opencivil.material.basis import Baustoff
from opencivil.material.betonstahl import FLIESSDEHNUNG
from opencivil.nachweis.mindestbewehrung import (
    protokoll_zulaessige_stahlspannung, zulaessige_stahlspannung,
)
from opencivil.nachweis.querschnittsloeser import (
    Ebene, Faserloeser, protokoll_verfahren, protokoll_wirksamer_modul,
)
from opencivil.querschnitt.gesetzwahl import (
    Rechenart, Rechenarten, Rechenwahl, Werkstoffsatz, Wertesaetze,
)
from opencivil.nachweis.rechenwahl import (
    Betonkennwerte, betonbezuege, bezuege_vereinen, gesetze, lagenbezuege, protokoll_gesetze,
    protokoll_rechenwahl, staehle, stahlbezuege, stahllagen,
)
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.nachweis.spannungsgrenzen import (
    FLIESSABSTAND, Grenzen, Spannungsgrenze, Stahlzustand, Stelle, je_stahl, nach_stahl,
)
from opencivil.querschnitt.platte import Richtung

#: Womit die Stahlspannungen rechnen, wenn das Kapitel nichts anderes waehlt:
#: praezise, mit charakteristischen Werten -- ein Gebrauchsnachweis fragt,
#: was der Querschnitt tut, nicht was er darf. Die Norm verlangt Mittelwerte
#: (SIA 262:2025, 4.4.1.2): beim Stahl gibt es nur f_yk, beim Beton laege
#: f_cm hoeher als f_ck -- f_ck liegt sicher (``notizbuch/Notizen/TODO.md``).
VORGABE = Rechenwahl(saetze=Wertesaetze.alle(Werkstoffsatz.CHARAKTERISTISCH),
                     arten=Rechenarten.alle(Rechenart.PARABEL))

#: Wie beide Kapitel der Stahlspannung rechnen, fuer ihre Hilfe.
_WIE = [
    [T("Werte"), T("je Material nach Rechenwahl; Vorgabe {VORGABE.saetze.vorgabe.mit_kennwerten}, "
                "{VORGABE.arten.vorgabe.kurz}", VORGABE=VORGABE)],
    ["φ", T("nach Rechenwahl → E_c,eff = E_cm / (1 + φ), nur {Rechenart.PARABEL.kurz}",
             Rechenart=Rechenart)],
]

#: Was hinter dem Fragezeichen der beiden Kapitel steht, bei Platte und
#: Querschnittsanalyse gleich; jedes Bauteil stellt seine Zeilen voran
#: (``katalog.stahlspannung.hilfe``). Die Vorgabe aus :data:`VORGABE`, die
#: Grenze gegen das Fliessen aus
#: :data:`~opencivil.nachweis.spannungsgrenzen.FLIESSABSTAND`. Bis
#: 2026-12-11 stand sie in web/js/nachweise.js und schrieb beides ab.
HILFE = {
    "quasistaendig": {"zeilen": _WIE, "formel": "σ_s ≤ σ_s,adm (Tab. 17)"},
    "haeufig": {
        "zeilen": [[T("Grenze"), T("je Stahl aus seinem f_yd")], *_WIE],
        "formel": (f"σ_s ≤ f_yd − {Groesse.aus_si(FLIESSABSTAND, N_PRO_MM2).formatiert(0)} "
                   f"{N_PRO_MM2.beschriftung}"),
    },
}


@dataclass(frozen=True)
class Gebrauchsfall:
    """
    Eine Schnittgroessenkombination unter Gebrauchslast -- an der Platte.

    Haeufig oder quasi-staendig -- das sagt nicht der Fall, sondern der
    Nachweis, dem er mitgegeben wird. Der gezeichnete Querschnitt nimmt
    seinen :class:`~opencivil.querschnitt.analyse.Lastfall`.
    """

    name: str
    M_Ed: Groesse
    N_Ed: Groesse

    @property
    def kennung(self) -> str:
        return kennung_aus(self.name)


def aus_der_tragsicherheit(anteil: float) -> str:
    """
    Was hinter einem Lastfall «Feld (70 %)» steckt -- eine Annahme, die der
    Bericht nennt, wo solche Fälle laut mitrechnen (Benutzer, 2026-12-03:
    70 % und 60 % bleiben, aber ausdrücklich). SIA 260:2013, 4.4.4.4 an der
    Textschicht des Scans geprüft; die Zahlen des Beispiels mit γ_G = 1.35,
    γ_Q = 1.5 und ψ für Wohnen, wie im TODO hergeleitet.
    """
    return (T("Die Lastfälle mit «({anteil:g} %)» im Namen sind die Kombinationen der "
              "Tragsicherheit mit {anteil:g} % ihrer Schnittgrössen – eine Annahme des Werkzeugs,"
              " keine Kombination nach SIA 260:2013 (4.4.4.4, (21), (22)). Dort hängt der Anteil "
              "von Eigenlast, Nutzlast und ihren Beiwerten ψ ab (Anhang A, Tabelle 2): mit γ_G = "
              "1.35 und γ_Q = 1.5 etwa bei Wohnen, g = 5 und q = 2 kN/m², 62 % häufig und 57 % "
              "quasi-ständig, unter Eigenlast allein 74 %. Der Anteil lässt sich je Bauteil "
              "ändern; eigene Gebrauchsfälle stehen daneben.", anteil=anteil))


# ===========================================================================
# Was jede Stahlspannung festlegt
# ===========================================================================


def protokoll_festlegungen(p: Protokoll, wahl: Rechenwahl) -> None:
    """
    Die ersten beiden der drei Festlegungen hinter jeder Stahlspannung:
    Kriechen und Werkstoffgesetze. Die dritte, die Grenze, schreibt danach
    die Grenze selbst (:meth:`Spannungsgrenze.festlegung`). Fuer die Platte
    und den gezeichneten Querschnitt dieselben Absaetze.
    """
    p.titel(T("Welche Werte angesetzt werden"), ebene=3)
    p.erklaerung(
        T("Drei Festlegungen stecken in jeder Zahl unten, und alle drei sind Auslegung der Norm "
          "und nicht Rechnung. Erstens das Kriechen: angesetzt wird das φ dieses Kapitels. Ein "
          "grösseres φ weicht den Beton auf, die Druckzone wächst, der Hebelarm wird kleiner und "
          "die Stahlspannung damit grösser; mit φ = 0 gehen die Spannungen zurück, und der "
          "Nachweis geht leichter auf. Mit dem Spannungsblock hängt kein Gesetz am Modul – dort "
          "wirkt φ nicht.")
    )
    satz = wahl.saetze.einheitlich
    if satz is Werkstoffsatz.CHARAKTERISTISCH:
        p.erklaerung(
            T("Zweitens die Werkstoffgesetze: sie rechnen ohne Teilsicherheitsbeiwerte. Der Stahl"
              " ist linear bis f_yk und fliesst dann, der Beton trägt höchstens f_ck. Die Norm "
              "verlangt im Gebrauch Mittelwerte (SIA 262:2025, 4.4.1.2). Einen Mittelwert der "
              "Fliessgrenze nennt sie nicht, darum f_yk. Beim Beton wäre es f_cm, das höher "
              "liegt: mit f_ck kommt der Beton früher an seine Grenze, und die Stahlspannung wird"
              " eher grösser – das liegt auf der sicheren Seite. Läge das Plateau des Stahls bei "
              "f_yd, bliebe jede Stahlspannung darunter, und eine Grenze darüber könnte nie "
              "überschritten werden.")
        )
    elif satz is Werkstoffsatz.BEMESSUNG:
        p.erklaerung(
            T("Zweitens die Werkstoffgesetze: sie rechnen hier mit den Bemessungswerten f_cd und "
              "f_yd. Das Plateau des Stahls liegt damit bei f_yd – eine Stahlspannung darüber "
              "gibt es nicht, und eine Grenze darüber kann nicht überschritten werden.")
        )
    else:
        p.erklaerung(
            T("Zweitens die Werkstoffgesetze: jeder Baustoff rechnet mit seinen Werten, wie oben "
              "gewählt – charakteristisch ohne Teilsicherheitsbeiwerte, mit Bemessungswerten mit "
              "ihnen. Ein Stahl mit f_yd hat sein Plateau dort: eine Stahlspannung darüber gibt "
              "es bei ihm nicht, und eine Grenze darüber kann nicht überschritten werden.")
        )
    if wahl.arten.mit_block:
        p.erklaerung(
            T("Mit dem Spannungsblock trägt der Beton unter (1 − 0.85)·ε_c2d nichts. Unter "
              "Gebrauchslast liegt die Druckresultierende damit am Rand, und der Hebelarm wird "
              "beinahe d – die Stahlspannung kleiner, als der Querschnitt sie hat. Der Block ist "
              "ein Modell für den Bruch."))


#: Was verglichen wird, wenn die Bewehrung fliesst -- siehe Dateikopf.
VERGLEICH_BEIM_FLIESSEN = (
    T("Fliesst die Bewehrung, bleibt ihre Spannung am Plateau stehen, während die Dehnung "
      "weiterwächst. Verglichen wird dann die Dehnung: ε_s gegen ε_s,adm = σ_s,adm / E_s. Solange"
      " der Stahl elastisch bleibt, ist das genau der Spannungsvergleich; fliesst er, fällt der "
      "Nachweis durch, und zwar um so deutlicher, je weiter er gedehnt ist.")
)


# ===========================================================================
# Wo die Stahlspannung nachgewiesen wird
# ===========================================================================


class Stahlebene(Protocol):
    """Was der Nachweis von der Ebene eines Falls liest -- je Stelle Dehnung und Spannung."""

    konvergiert: bool
    verfehlt: bool
    eps_s: Tuple[float, ...]
    sigma_s: Tuple[float, ...]


class Stahlspannungsort(ABC):
    """
    Was :class:`Spannungsbegrenzung` von seiner Geometrie wissen muss -- und
    nicht mehr: die Platte je Tragrichtung (:class:`PlattenStellen`), der
    gezeichnete Querschnitt
    (:class:`~opencivil.nachweis.qa_gebrauch.AnalyseStellen`).

    Je Rechnung bereitet der Ort seinen Zustand vor (:meth:`zustand`): die
    Stellen, an denen gemessen wird, und was er sonst braucht. Je Fall findet
    er die Ebene (:meth:`ebene`). Die Grenze aus der Rissbreite gehoert ihm
    (:meth:`aus_rissbreite`), und die Absaetze, die nur er schreiben kann.

    Was in Kennungen, Zeichen und Titeln anders heisst, sagen die Woerter
    unten -- so blieben Bericht und Kennungen beider Geometrien, wie sie vor
    der Zusammenlegung waren (2026-10-17).
    """

    name: str
    abschnitt: Abschnitt

    #: Die Tragrichtung, wo es eine gibt -- sie steht im Namen jedes Urteils.
    richtung: Optional[Richtung] = None
    #: Im Index des Erfuellungsgrads nach der Grenze -- bei der Platte «,x».
    zeichen: str = ""
    #: Im Titel des Nachweises nach «Einwirkung» -- bei der Platte « in x-Richtung».
    beschriftung: str = ""
    #: Im Titel der Herleitung -- bei der Platte « – in x-Richtung».
    titelzusatz: str = ""
    #: Der Index an ε_s und σ_s -- bei der Platte «{s,x}».
    stahlindex: str = "s"
    #: Woran gemessen wird: der zweite Satz der Herleitung.
    messung: str = ""
    #: Mit welchem Durchmesser die Grenze aus der Rissbreite gilt, als Satz.
    regel_der_rissbreite: str = ""
    #: Die Baustoffe, mit denen gerechnet wird -- die Rechenwahl nennt sie,
    #: wenn ihre Wertesaetze verschieden sind.
    baustoffe: Tuple[Baustoff, ...] = ()

    @abstractmethod
    def basis(self, grenze: Type[Spannungsgrenze]) -> str:
        """Die Kennung des Nachweises mit dieser Grenze."""

    @abstractmethod
    def bezuege(self, wahl: Rechenwahl) -> List[Eingabebezug]:
        """Was die Rechnung liest, mit jeder Grenze."""

    def stahlbezuege(self, kennwerte: Sequence[str]) -> List[Eingabebezug]:
        """Diese Kennwerte je Stahl -- wo sie nicht schon in :meth:`bezuege` stehen."""
        return []

    def rissbreitenbezuege(self) -> List[Eingabebezug]:
        """Was die Grenze aus der Rissbreite liest, ueber :meth:`bezuege` hinaus."""
        return []

    @abstractmethod
    def zustand(self, e: Eingaben, wahl: Rechenwahl) -> Stahlzustand:
        """Was eine Rechnung braucht, aus ihren Eingaben."""

    @abstractmethod
    def aus_rissbreite(self, zustand: Stahlzustand, e: Eingaben, p: Protokoll,
                       anforderung: Rissanforderung, basis: str) -> Grenzen:
        """``sigma_s,adm`` jeder Stelle aus der Rissbreite -- gerechnet und hergeleitet."""

    @abstractmethod
    def ebene(self, zustand: Stahlzustand, fall) -> Stahlebene:
        """Die Dehnungsebene, die den Fall traegt -- auch eine ohne Gleichgewicht."""

    @abstractmethod
    def keine_ebene(self, fall) -> str:
        """Was dasteht, wo sich zum Fall keine Ebene findet."""

    @abstractmethod
    def begruendung(self, zustand: Stahlzustand, erg: "Fallergebnis") -> str:
        """Die Begruendung des Urteils -- mit dem Satz des Vergleichs."""

    @abstractmethod
    def dehnungsgrenze(self, basis: str, werte: Zwischenwerte, erg: "Fallergebnis") -> Wert:
        """``eps_s,adm`` als Wert, fuer den Vergleich, wenn der Stahl fliesst."""

    def protokoll_vor_den_grenzen(self, p: Protokoll, e: Eingaben, zustand: Stahlzustand,
                                  wahl: Rechenwahl, phi: Wert, basis: str) -> None:
        """Was vor der Grenze steht -- bei der Platte der wirksame Modul."""

    @abstractmethod
    def protokoll_gesetze(self, p: Protokoll, e: Eingaben, zustand: Stahlzustand,
                          wahl: Rechenwahl, basis: str) -> None:
        """Die Werkstoffgesetze, wie gerechnet wird."""

    @abstractmethod
    def protokoll_verfahren(self, p: Protokoll, zustand: Stahlzustand,
                            wahl: Rechenwahl) -> None:
        """Wie die Dehnungsebene gefunden wird."""

    @abstractmethod
    def protokoll_einwirkung(self, p: Protokoll, fall, index: str) -> None:
        """Die Schnittgroessen des Falls."""

    @abstractmethod
    def protokoll_ebene(self, p: Protokoll, werte: Zwischenwerte, zustand: Stahlzustand,
                        grenzen: Grenzen, erg: "Fallergebnis") -> None:
        """Die gefundene Ebene, ihre Probe und was der Ort dazu sagt."""


@dataclass
class Fallergebnis(Fallausgang):
    """
    Was der Nachweis fuer einen Lastfall gefunden hat. Sein Ausgang stellt
    Spannungen gegeneinander, solange der Stahl elastisch bleibt; fliesst
    er, Dehnungen -- sonst stuende ``f_yk`` neben ``f_yk`` und daneben
    «nicht erfuellt», richtig gerechnet und doch nicht zu lesen. Entschieden
    wird das einmal, in :meth:`Spannungsbegrenzung._vergleich`. Nicht
    fuehrbar ohne Bewehrung und ohne Gleichgewichtslage.
    """

    fall: object
    """Bei der Platte ein :class:`Gebrauchsfall`, am gezeichneten Querschnitt ein Lastfall."""

    ebene: Optional[Stahlebene] = None
    """Die Ebene, die der Ort fand -- fehlt nur ohne Bewehrung."""

    stelle: int = 0
    """Die massgebende Stelle: die gezogene mit dem kleinsten Erfuellungsgrad."""

    eps_s: float = 0.0
    """Ihre Dehnung -- die groesste Zugdehnung, wo nur ein Stahl liegt."""

    sigma_s: float = 0.0
    """Die Spannung dazu, in Pa -- auf dem Plateau ``f_yk``."""

    E_s: float = 0.0
    sigma_s_adm: float = 0.0
    eps_s_adm: float = 0.0
    """``sigma_s_adm / E_s`` -- dagegen wird gemessen, wenn der Stahl fliesst."""

    eps_y: float = 0.0
    """Die Fliessdehnung ``f_s / E_s``."""

    stahl: Optional[Baustoff] = None
    """
    Der Stahl der massgebenden Stelle -- seine Grenze, sein ``E_s`` und seine
    Fliessdehnung gelten. Mit verschiedenen Staehlen ist massgebend die
    gezogene Stelle mit dem kleinsten Erfuellungsgrad, nicht die am
    staerksten gedehnte.
    """

    konvergiert: bool = True
    satz: str = ""
    """Der Vergleich als Satz, fuer die Begruendung."""

    @property
    def fliesst(self) -> bool:
        """Ob die massgebende Stelle auf dem Plateau liegt."""
        return self.eps_s > self.eps_y


# ===========================================================================
# Die Platte
# ===========================================================================


@dataclass(frozen=True)
class _Plattenzustand(Stahlzustand):
    """Dazu der Loeser der Tragrichtung und die Kennwerte des Betons."""

    loeser: Faserloeser
    w: Betonkennwerte


class PlattenStellen(Stahlspannungsort):
    """
    Die Platte in einer Tragrichtung: Stellen sind ihre Lagen -- in der
    Handrechnung je Seite eine. Die Grenze aus der Rissbreite gilt mit dem
    dicksten Stab der Tragrichtung, fuer jede Lage dieselbe.

    **Massgebend ist der dickste Stab der Tragrichtung.** Anders als bei der
    Rissnormalkraft, wo je Lage ein Urteil faellt und die Grenze zu *dieser*
    Lage gehoert: hier kommt sigma_s aus dem Faserintegral ueber den ganzen
    Querschnitt, und welche Lage die groesste Zugspannung traegt, wechselt mit
    dem Lastfall -- bei einem Feldmoment die untere, bei einem Stuetzmoment
    die obere. Der dickste Stab gibt die kleinste zulaessige Spannung; das
    liegt fuer jede der beiden auf der sicheren Seite.
    """

    regel_der_rissbreite = (
        T("Massgebend ist der dickste Stab der Tragrichtung. Welche Lage die grösste Zugspannung "
          "trägt, wechselt mit dem Lastfall – bei einem Feldmoment die untere, bei einem "
          "Stützmoment die obere –, und der dickste Stab gibt die kleinste zulässige Spannung. "
          "Das liegt für beide auf der sicheren Seite."))

    def __init__(self, querschnitt, richtung: Richtung) -> None:
        self.posten = querschnitt.posten_in_richtung(richtung)
        if not self.posten:
            raise ValueError(
                T("Querschnitt '{querschnitt.name}': in {richtung.beschriftung} liegt keine "
                  "Bewehrung.", querschnitt=querschnitt, richtung=richtung))
        self.querschnitt = querschnitt
        self.richtung = richtung
        self.staehle = tuple(staehle(self.posten))
        """
        Die Staehle dieser Richtung -- je Seite einer, der Editor laesst sie
        verschieden waehlen. Jeder bekommt seine eigene Grenze.
        """
        self.baustoffe = (querschnitt.beton, *self.staehle)
        self.name = querschnitt.name
        self.abschnitt = querschnitt.abschnitt
        r = richtung.value
        self.zeichen = f",{r}"
        # Mit dem Leerschlag davor, als Satz: so übersetzt sich die Richtung.
        self.beschriftung = verbunden(("", richtung.beschriftung), " ")
        self.titelzusatz = verbunden(("", richtung.beschriftung), " – ")
        self.stahlindex = f"{{s,{r}}}"
        mehrere = (T(" Liegen unten und oben verschiedene Stähle, hat jeder seine Grenze, und "
                     "massgebend ist die gezogene Lage mit dem kleinsten Erfüllungsgrad.") if len(self.staehle) > 1 else "")
        self.messung = (
            T("Gerechnet wird am gerissenen Querschnitt: der Beton nimmt keinen Zug auf (SIA "
              "262:2025, 4.1.4.1.4). Die Bewehrung wirkt auf Zug und auf Druck – nur in der "
              "Handrechnung zählt die gedrückte nicht. Gemessen wird an der am stärksten "
              "gezogenen Lage.{mehrere}", mehrere=mehrere))

    def basis(self, grenze: Type[Spannungsgrenze]) -> str:
        return f"{self.querschnitt.id}.nachweis.{grenze.idteil}.{self.richtung.value}"

    def bezuege(self, wahl: Rechenwahl) -> List[Eingabebezug]:
        q = self.querschnitt
        return [
            Eingabebezug("h", q.id_von("h")),
            Eingabebezug("b", q.id_breite(self.richtung)),
        ] + betonbezuege(wahl.satz(q.beton), q.beton) + lagenbezuege(self.posten, wahl)

    def stahlbezuege(self, kennwerte: Sequence[str]) -> List[Eingabebezug]:
        return stahlbezuege(self.posten, kennwerte)

    def rissbreitenbezuege(self) -> List[Eingabebezug]:
        return stahlbezuege(self.posten, ("f_yk", "E_s")) + [
            Eingabebezug("f_ctm", self.querschnitt.beton.id_von("f_ctm")),
        ] + [b for q in self.posten for b in q.bezuege("phi")]

    def zustand(self, e: Eingaben, wahl: Rechenwahl) -> _Plattenzustand:
        w = Betonkennwerte.aus_eingaben(e, wahl, self.querschnitt.beton)
        lagen = stahllagen(self.posten, wahl, e.si_nach_id())
        loeser = gesetze(wahl, w).loeser(h=e.g("h").si, b=e.g("b").si, lagen=lagen)
        nach_sorte = {kennung_aus(s.id): s for s in self.staehle}
        return _Plattenzustand(
            stellen=tuple(Stelle(stahl=nach_sorte[l.sorte], E_s=l.stahl.E_s, eps_y=l.stahl.eps_yd)
                          for l in loeser.lagen),
            staehle=self.staehle, loeser=loeser, w=w)

    def aus_rissbreite(self, zustand: Stahlzustand, e: Eingaben, p: Protokoll,
                       anforderung: Rissanforderung, basis: str) -> Grenzen:
        f_ctm = e.g("f_ctm").si
        durchmesser = max(e.g(q.name("phi")).si for q in self.posten)
        werte = Zwischenwerte(basis)
        dm = werte.laenge("dm_max", r"\varnothing_{max}", durchmesser, stellen=0)
        if anforderung.rissbreite is not None:
            p.wert(dm, titel=T("Dickster Stab der Tragrichtung"))

        grenzen = nach_stahl(zustand, lambda stahl: zulaessige_stahlspannung(
            anforderung=anforderung, f_yk=e.g(stahl.eingabename("f_yk")).si,
            E_s=e.g(stahl.eingabename("E_s")).si, f_ctm=f_ctm, durchmesser=durchmesser))
        for gruppe in grenzen.gruppen:
            stahl = gruppe.stahl
            name, symbol = je_stahl("sigma_s_adm", r"\sigma_{s,adm}", stahl, self.staehle)
            gruppe.wert = Zwischenwerte(basis).spannung(name, symbol, gruppe.sigma, T("Widerstand"))
            protokoll_zulaessige_stahlspannung(
                p, gruppe.wert, anforderung=anforderung, f_yk=e[stahl.eingabename("f_yk")],
                E_s=e[stahl.eingabename("E_s")], f_ctm=e["f_ctm"], durchmesser=dm,
                basis=basis if len(self.staehle) == 1 else f"{basis}.{kennung_aus(stahl.id)}")
        return grenzen

    def ebene(self, zustand: _Plattenzustand, fall: Gebrauchsfall) -> Ebene:
        return zustand.loeser.loese(N_Ed=fall.N_Ed.si, M_Ed=fall.M_Ed.si)

    def keine_ebene(self, fall: Gebrauchsfall) -> str:
        return T("Keine Dehnungsebene für M = {M} kNm, N = {N} kN → nicht aufnehmbar.",
                 M=fall.M_Ed.formatiert(1, KNM), N=fall.N_Ed.formatiert(1, KN))

    def begruendung(self, zustand: Stahlzustand, erg: Fallergebnis) -> str:
        return T("ε_m = {eps_m:.4f} ‰, χ = {chi:.5f} 1/m. {satz}",
                 eps_m=erg.ebene.eps_m * 1e3, chi=erg.ebene.chi, satz=erg.satz)

    def dehnungsgrenze(self, basis: str, werte: Zwischenwerte, erg: Fallergebnis) -> Wert:
        name, symbol = je_stahl("eps_s_adm", r"\varepsilon_{s,adm}", erg.stahl, self.staehle)
        return Zwischenwerte(basis).dehnung(name, symbol, erg.eps_s_adm, T("Widerstand"))

    def protokoll_vor_den_grenzen(self, p: Protokoll, e: Eingaben, zustand: _Plattenzustand,
                                  wahl: Rechenwahl, phi: Wert, basis: str) -> None:
        if wahl.arten.mit_kriechzahl:
            protokoll_wirksamer_modul(p, e["E_cm"], phi, basis,
                                      titel=T("Wirksamer Elastizitätsmodul"))

    def protokoll_gesetze(self, p: Protokoll, e: Eingaben, zustand: Stahlzustand,
                          wahl: Rechenwahl, basis: str) -> None:
        protokoll_gesetze(p, wahl, e, basis, titel=T("Werkstoffgesetze im Gebrauchszustand"),
                          beton=self.querschnitt.beton, posten=self.posten)

    def protokoll_verfahren(self, p: Protokoll, zustand: _Plattenzustand,
                            wahl: Rechenwahl) -> None:
        protokoll_verfahren(p, eps_c2d=zustand.w.eps_c2d,
                            verdraengt=wahl.art is not Rechenart.HANDRECHNUNG,
                            suche=zustand.loeser.suche)

    def protokoll_einwirkung(self, p: Protokoll, fall: Gebrauchsfall, index: str) -> None:
        p.gleichung(
            rf"M_{{Ed,{index}}} = {fall.M_Ed.als_latex(1, KNM)} \qquad "
            rf"N_{{Ed,{index}}} = {fall.N_Ed.als_latex(1, KN)}",
            titel=T("Einwirkung"))

    def protokoll_ebene(self, p: Protokoll, werte: Zwischenwerte, zustand: Stahlzustand,
                        grenzen: Grenzen, erg: Fallergebnis) -> None:
        ebene = erg.ebene
        eps_m = werte.dehnung("eps_m", r"\varepsilon_m", ebene.eps_m, stellen=4)
        chi = werte.kruemmung("chi", r"\chi", ebene.chi)
        p.gleichung(
            rf"{angabe(eps_m)} \qquad {angabe(chi)} \qquad "
            r"\varepsilon(z) = \varepsilon_m + \chi \cdot \left(z - \tfrac{h}{2}\right)",
            titel=T("Gefundene Dehnungsebene"))
        N_int = werte.kraft("N_int", "N_{int}", ebene.N_int)
        M_int = werte.moment("M_int", "M_{int}", ebene.M_int)
        p.gleichung(
            rf"{angabe(N_int)} \;\checkmark \qquad {angabe(M_int)} \;\checkmark",
            titel=T("Probe: die Ebene erzeugt die Einwirkung"))


# ===========================================================================
# Der Nachweis
# ===========================================================================


class Spannungsbegrenzung(Teilnachweis):
    """
    Stahlspannung unter Gebrauchslast gegen eine Grenze -- an der Platte je
    Tragrichtung, am gezeichneten Querschnitt; wo, sagt ``ort``.

    Ein Urteil je Lastfall. Gerechnet wird am gerissenen Querschnitt, womit,
    sagt ``wahl``; wogegen gehalten wird, sagt ``grenze``.
    """

    @property
    def thema(self) -> str:
        """Je Grenze eines: gegen Fliessen oder aus der Rissbreite."""
        return self.grenze.thema

    @property
    def langname(self) -> str:
        return self.grenze.langname

    def __init__(
        self,
        ort: Stahlspannungsort,
        faelle: Sequence,
        *,
        grenze: Type[Spannungsgrenze],
        anforderung: Rissanforderung,
        wahl: Rechenwahl = VORGABE,
        anteil: Optional[float] = None,
    ) -> None:
        if not faelle:
            raise ValueError(T("Ohne Lastfall gibt es nichts zu begrenzen."))
        self.ort = ort
        self.richtung = ort.richtung
        self.faelle = list(faelle)
        self.grenze = grenze
        self.anforderung = anforderung
        self.wahl = wahl
        #: Mit welchem Anteil in % Fälle aus der Tragsicherheit laut
        #: mitrechnen -- ``None``, wo keiner es tut. Die Herleitung nennt ihn.
        self.anteil = anteil

        basis = ort.basis(grenze)
        self.d_ausnutzung = grade_je_fall(
            basis, self.faelle, f"eff,{grenze.symbolteil}{ort.zeichen}",
            T("Erfüllungsgrad {grenze.thema}{ort.beschriftung}", grenze=grenze, ort=ort),
                                          grenze.referenz)
        # Was die Grenze braucht, kann schon dastehen -- E_s und f_yk braucht
        # auch das Werkstoffgesetz. Dieselbe Zahl unter zwei Namen zu fuehren
        # hiesse, sie zweimal zu lesen.
        bezuege = bezuege_vereinen(ort.bezuege(wahl), grenze.bezuege(ort))
        super().__init__(
            basis,
            ausgaben=list(self.d_ausnutzung.values()),
            bezuege=bezuege,
            titel=(T("Stahlspannung unter {grenze.einwirkung} Einwirkung{ort.beschriftung} – "
                     "{ort.name}", grenze=grenze, ort=ort)),
            referenz=grenze.referenz,
            abschnitt=ort.abschnitt,
        )

    # -- Rechnen ------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll):
        zustand = self.ort.zustand(e, self.wahl)
        grenzen = self._protokoll_ansatz(p, e, zustand)

        def ein_teil(fall) -> Fallergebnis:
            erg = self._einen_fall(zustand, grenzen, fall)
            # Ausgeschaltete Lastfaelle rechnen mit und schweigen dabei.
            if not self.leise(fall.name):
                with p.fall(fall.name):
                    self._protokoll_fall(p, e, zustand, grenzen, erg)
            return erg

        return self.je_teil(p, self.faelle, ein_teil, befund=Fallbefund())

    def urteil_des_teils(self, fall, erg: Fallergebnis) -> NachweisUrteil:
        return self.urteil(self.grad_des_teils(fall), self.teilname(fall), erg.ausgang,
                           erg.begruendung, art=self.grenze.art, still=self.leise(fall.name))

    def _einen_fall(self, zustand: Stahlzustand, grenzen: Grenzen, fall) -> Fallergebnis:
        erg = Fallergebnis(fall=fall)
        stellen = zustand.stellen
        if not stellen:
            erg.begruendung = T("Ohne Betonstahl → kein Nachweis.")
            return erg
        erg.ebene = ebene = self.ort.ebene(zustand, fall)
        # Nur gezogene Bewehrung: eine gedrueckte Stelle hat keine
        # Zugspannung, die zu begrenzen waere. Massgebend ist der kleinste
        # Erfuellungsgrad, gemessen an der *Dehnung* -- auf dem Plateau haben
        # mehrere Stellen dieselbe Spannung, aber nur eine ist am weitesten
        # gedehnt. Bei einem Stahl ist das die am staerksten gedehnte Stelle;
        # bei mehreren zaehlt die Grenze jeder Stelle mit. Ohne gezogene
        # Stelle steht die strengste Grenze da. Gleich bis auf die Rundung
        # heisst gleich: dann ist es die erste.
        zug = ([(glatt(grenzen.sigma(i) / (st.E_s * eps), 9), -glatt(eps, 9), i)
                for i, (st, eps) in enumerate(zip(stellen, ebene.eps_s)) if eps > 0.0]
               if ebene.konvergiert else [])
        i = erg.stelle = min(zug)[2] if zug else grenzen.strengste
        stelle = stellen[i]
        erg.stahl, erg.E_s, erg.eps_y = stelle.stahl, stelle.E_s, stelle.eps_y
        erg.sigma_s_adm = grenze = grenzen.sigma(i)
        erg.eps_s_adm = grenze / stelle.E_s
        if zug:
            erg.eps_s, erg.sigma_s = ebene.eps_s[i], ebene.sigma_s[i]
        erg.konvergiert = ebene.konvergiert
        if not ebene.konvergiert:
            erg.begruendung = (
                self.wahl.arten.ohne_ebene if ebene.verfehlt else self.ort.keine_ebene(fall))
            return erg

        erg.ausgang = self._vergleich(erg, grenzen)
        erg.satz = self._satz(erg)
        erg.begruendung = self.ort.begruendung(zustand, erg)
        return erg

    def _vergleich(self, erg: Fallergebnis, grenzen: Grenzen) -> Vergleich:
        """
        Spannungen oder Dehnungen -- die eine Stelle, die das entscheidet.

        Gemessen wird an der Dehnung, siehe Dateikopf: elastisch ist
        ``E_s * eps_s`` dieselbe Zahl wie ``sigma_s`` -- Bit fuer Bit, denn das
        Gesetz rechnet dort genau dieses Produkt. Ohne Zug steht null da, und
        es gibt nichts zu begrenzen.
        """
        werte = Zwischenwerte(f"{self.id}.{erg.fall.kennung}")
        index = self.ort.stahlindex
        if erg.fliesst:
            return Vergleich(
                werte.dehnung("eps_s", rf"\varepsilon_{index}", erg.eps_s, T("Einwirkung")),
                self.ort.dehnungsgrenze(self.id, werte, erg))
        return Vergleich(
            werte.spannung("sigma_s", rf"\sigma_{index}", erg.sigma_s, T("Einwirkung")),
            grenzen.gruppe(erg.stelle).wert)

    @staticmethod
    def _satz(erg: Fallergebnis) -> str:
        """Der Vergleich als Satz -- in der Groesse, die verglichen wurde."""
        zeichen = "≤" if erg.erfuellt else ">"
        if erg.fliesst:
            return (T("Stahl fliesst (ε_s = {erg_eps_s:.2f} ‰ > ε_y = {erg_eps_y:.2f} ‰): ε_s "
                      "{zeichen} ε_s,adm = {erg_eps_s_adm:.2f} ‰.",
                      erg_eps_s=erg.eps_s * 1000.0, erg_eps_y=erg.eps_y * 1000.0, zeichen=zeichen,
                      erg_eps_s_adm=erg.eps_s_adm * 1000.0))
        # Nur Zeichen und Zahlen: in jeder Sprache gleich.
        return (f"σ_s = {erg.sigma_s / 1e6:.0f} N/mm² {zeichen} "
                f"σ_s,adm = {erg.sigma_s_adm / 1e6:.0f} N/mm².")

    # -- Mitschrift ---------------------------------------------------------

    def _protokoll_ansatz(self, p: Protokoll, e: Eingaben, zustand: Stahlzustand) -> Grenzen:
        """Was fuer alle Faelle gilt -- und die Grenzen, die dabei entstehen."""
        g, ort, wahl = self.grenze, self.ort, self.wahl
        p.titel(T("Stahlspannung unter {g.einwirkung} Einwirkung{ort.titelzusatz}", g=g, ort=ort))
        p.erklaerung(verbunden((g.einleitung, ort.messung)))
        if self.anteil is not None:
            p.annahme(aus_der_tragsicherheit(self.anteil))
        phi = protokoll_rechenwahl(p, wahl, self.id, ort.baustoffe)
        ort.protokoll_vor_den_grenzen(p, e, zustand, wahl, phi, self.id)
        grenzen = g.bestimmen(ort, zustand, e, p, self.anforderung, self.id)
        protokoll_festlegungen(p, wahl)
        ort.protokoll_gesetze(p, e, zustand, wahl, self.id)
        g.festlegung(p, ort, self.anforderung)
        p.erklaerung(VERGLEICH_BEIM_FLIESSEN)
        p.titel(T("Wie die Dehnungsebene gefunden wird"), ebene=3)
        ort.protokoll_verfahren(p, zustand, wahl)
        return grenzen

    def _protokoll_fall(self, p: Protokoll, e: Eingaben, zustand: Stahlzustand,
                        grenzen: Grenzen, erg: Fallergebnis) -> None:
        fall = erg.fall
        p.titel(verbunden((self.grenze.fallwort, fall.name), " – "), ebene=3)
        self.ort.protokoll_einwirkung(p, fall, self.grenze.lastindex)
        if not erg.machbar:
            p.text(erg.begruendung)
            return

        werte = Zwischenwerte(f"{self.id}.{fall.kennung}")
        self.ort.protokoll_ebene(p, werte, zustand, grenzen, erg)
        wirkt, grenze = erg.ausgang.einwirkung, erg.ausgang.widerstand
        if erg.fliesst:
            self._protokoll_fliessen(p, e, erg, grenzen, werte, wirkt, grenze)
        else:
            p.gleichung(bedingung(angabe(wirkt), r"\le", angabe(grenze), erg.erfuellt),
                        titel=T("Grösste Zugspannung in der Bewehrung"))
        erg.ausgang.zeile(p, self.d_ausnutzung[fall.name])

    def _protokoll_fliessen(self, p: Protokoll, e: Eingaben, erg: Fallergebnis,
                            grenzen: Grenzen, werte: Zwischenwerte, wirkt: Wert,
                            grenze: Wert) -> None:
        """Der Fall, in dem die Spannung am Plateau stehen bleibt."""
        E_s = e[erg.stahl.eingabename("E_s")]
        p.text(T("Stahl fliesst (σ_s = {erg_sigma_s:.0f} N/mm²) → Vergleich über die Dehnung.",
                 erg_sigma_s=erg.sigma_s / 1000000.0))
        p.formel(werte.dehnung("eps_y", r"\varepsilon_y", erg.eps_y),
                 r"\frac{@f_s}{@E_s}", {"f_s": e[erg.stahl.eingabename(self.wahl.satz(erg.stahl).stahl)],
                                        "E_s": E_s},
                 titel=T("Grösste Zugdehnung in der Bewehrung"), name=FLIESSDEHNUNG,
                 nachsatz=rf"\quad < \quad {angabe(wirkt)}")
        p.formel(grenze, r"\frac{@sigma}{@E_s}",
                 {"sigma": grenzen.gruppe(erg.stelle).wert, "E_s": E_s},
                 titel=T("Zulässige Dehnung"),
                 nachsatz=vergleich(r"\ge", angabe(wirkt), erg.erfuellt))
