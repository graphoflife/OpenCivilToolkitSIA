"""
opencivil/bericht/zusammenfassung.py -- was in der Zusammenfassung steht.

VERANTWORTUNG:
Je Bauteil -- Platte, Querschnittsanalyse, Grundbruch oder Setzung -- die
gefuehrten Urteile und darunter die still verfehlten; dazu, was ueber der
Nachweistabelle steht (Angaben, Bewehrung, die Faktoren des Grundbruchs oder
die Schichten der Setzung)
und was darunter (Hinweise, stille Maengel). Als Bloecke und Saetze, nicht als
Aussehen: dieselben Stuecke setzt die Oberflaeche
(:func:`opencivil.web.api.zusammenfassungen`) und der Bericht
(:func:`opencivil.bericht.gliederung.bericht`), jede Darstellung auf ihre Art.

WARUM EIN EIGENES MODUL:
Vorher baute jede Darstellung ihre Zeilen selbst, und sie liefen schon
auseinander, bevor jemand es merkte: die Oberflaeche nannte einen still
verfehlten Nachweis mit seinem ausgeschriebenen Namen, die Konsole mit dem
langen Urteilsnamen; die eine liess leere Platten weg, die andere nicht; der
Bericht fasste die Nachweise flach zusammen, ohne Platten, sodass zwei
Kombinationen «Feld» zweier Platten nicht zu unterscheiden waren. Welche
Urteile zu einer Platte gehoeren, wie ein Nachweis in der Spalte heisst und
was unter der Tabelle steht, steht jetzt hier und nur hier.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Callable, Dict, List, Optional, Sequence, Tuple

from opencivil.core.nachweis import NachweisUrteil, gesamturteil
from opencivil.core.einheiten import MM, MM2, Groesse, fest
from opencivil.core.latex import Mathe, Zelle, als_text
from opencivil.core.protokoll import GleichungBlock, TabellenBlock
from opencivil.core.rechenwerk import Loesung
from opencivil.core.wert import Kennzahl, Wert, WertDef
from opencivil.boeschung import herleitung as boeschung
from opencivil.durchstanzen import kennwerte as durchstanzen
from opencivil.erdbeben import ersatzkraft
from opencivil.geotechnik import fundament, grundbruch, setzung
from opencivil.mauerwerk import uebersicht as mauerwerkuebersicht
from opencivil.pfahl import uebersicht as pfahluebersicht
from opencivil.querschnitt.platte import BREITE_Y_MM, Plattenquerschnitt
from opencivil.stabwerk.system import Meldung

if TYPE_CHECKING:
    from opencivil.projekt import Aufbau


@dataclass(frozen=True)
class Zeile:
    """Ein Urteil, wie es in der Zusammenfassung steht."""

    nachweis: str
    """
    Die Nachweisart ausgeschrieben. Jedes Urteil hat sie: :meth:`Nachweis.rechne`
    stempelt sie auf, aus ``LANGNAME`` oder dem Thema des Nachweises.
    """

    fall: str
    """Der Fall oder die Lage; leer, wo es keinen gibt."""

    widerstand: Optional[Wert]
    einwirkung: Optional[Wert]
    urteil: NachweisUrteil
    """Fuer alles Weitere: erfuellt, Grad, Begruendung, Hinweis."""

    @classmethod
    def aus(cls, urteil: NachweisUrteil) -> "Zeile":
        return cls(nachweis=urteil.langname,
                   fall=urteil.fall, widerstand=urteil.widerstand,
                   einwirkung=urteil.einwirkung, urteil=urteil)

    @property
    def bezeichnung(self) -> str:
        """Nachweis und Fall in einem -- fuer einen Satz, wo keine Spalten sind."""
        return " – ".join(teil for teil in (self.nachweis, self.fall) if teil)


@dataclass(frozen=True)
class Bauteil:
    """Die Zusammenfassung eines Bauteils -- einer Platte oder einer Analyse."""

    kennung: str
    name: str
    """Leer fuer die eine Gruppe eines Rechenwerks ohne Bauteile."""

    zeilen: List[Zeile]
    """Die gefuehrten Urteile -- je Nachweis mit Lagen nur die schlechtere."""

    stille: List[Zeile]
    """Was ausgeschaltet ist und trotzdem nicht aufgeht."""

    art: str = "platte"
    """``platte`` oder ``querschnittsanalyse`` -- was ueber der Tabelle steht,
    haengt daran."""

    @property
    def leer(self) -> bool:
        return not self.zeilen and not self.stille


@dataclass(frozen=True)
class Zusammenfassung:
    """Alle Bauteile, das Gesamturteil und was beim Aufbau auffiel."""

    bauteile: List[Bauteil]
    satz: str
    """
    Das Gesamturteil als Satz (:func:`~opencivil.core.nachweis.gesamturteil`):
    Bericht und Konsole sagen dasselbe, auch wenn sich ein Nachweis nicht
    fuehren liess.
    """

    gefuehrt: bool
    """Ob ueberhaupt einer gefuehrt wurde -- sonst gibt es kein Gesamturteil."""

    warnungen: List[str]


def zusammenfassen(aufbau: Optional["Aufbau"], loesung: Loesung) -> Zusammenfassung:
    """
    Die Zeilen je Bauteil, in der Reihenfolge der Beschreibung: erst die
    Platten, dann die Querschnittsanalysen. Eine Gruppe hat jedes Bauteil,
    das etwas zusammenzufassen hat: Nachweise, Kennzahlen oder den
    Schubfluss -- auch ohne Lastfall, wie auf dem Bildschirm; der Bericht
    sagt dann «Kein Nachweis geführt.» und zeigt den Rest. Ein Balkensystem
    hat nichts davon und darum keine Gruppe -- seine Ergebnisse stehen in
    seiner Herleitung.

    Die Urteile kommen fertig aus der Loesung: ohne die stillen, und je
    Nachweis, der seine Lagen sammelt, nur die schlechteste. Hier zu filtern
    hiesse, diese Regel ein zweites Mal zu schreiben.

    Ohne Aufbau -- ein Rechenwerk, das keine Bauteile kennt -- stehen alle
    Urteile in einer Gruppe ohne Namen. Ein Weg fuer beide Faelle, nicht zwei.
    """
    if aufbau is None:
        bauteile = [Bauteil(
            kennung="", name="",
            zeilen=[Zeile.aus(u) for u in loesung.gefuehrte_urteile],
            stille=[Zeile.aus(u) for u in loesung.stille_maengel],
        )]
    else:
        bauteile = [
            Bauteil(
                kennung=b.kennung,
                name=b.name,
                zeilen=[Zeile.aus(u) for u in
                        aufbau.urteile_von(b.kennung, loesung.gefuehrte_urteile)],
                stille=[Zeile.aus(u) for u in
                        aufbau.urteile_von(b.kennung, loesung.stille_maengel)],
                art=b.art.name,
            )
            for b in aufbau.bauteile()
            if b.nachweise or b.kennzahlen or b.schubfluss is not None
        ]
    return Zusammenfassung(
        bauteile=bauteile,
        satz=gesamturteil(loesung.gefuehrte_urteile),
        gefuehrt=bool(loesung.gefuehrte_urteile),
        warnungen=[w.text for w in aufbau.warnungen] if aufbau is not None else [],
    )


# ===========================================================================
# Die Nachweistabelle
# ===========================================================================

#: Eine Spalte *Urteil* gibt es nicht: sie stand neben dem Erfuellungsgrad
#: und sagte dasselbe noch einmal. *Nachweis* und *Bezeichnung* stehen
#: dagegen getrennt -- vorher stand dort ``M-N: Feld``, und zwei Kombinationen
#: gleichen Namens in x und y ergaben zweimal dieselbe Zeile.
NACHWEISKOPF: List[Zelle] = [
    "Nachweis", "Bezeichnung", "Widerstand", "Einwirkung", Mathe(r"\alpha_{eff}"),
]

#: Welche Spalte den Erfuellungsgrad traegt. Die Oberflaeche hinterlegt genau
#: sie -- zaehlen statt raten, sonst haenge die Einfaerbung an der Reihenfolge
#: der Kopfzeile.
GRAD_SPALTE = 4

#: Widerstand und Einwirkung: die Oberflaeche setzt sie uebereinander in eine
#: Zelle, der Bericht behaelt beide Spalten.
STAPEL_SPALTEN = (2, 3)

#: Nachweis und Bezeichnung duerfen umbrechen: mit zwei Formeln daneben
#: liefe die Tabelle im Bericht sonst ueber den Rand.
AUSRICHTUNG = "LLrrr"


def _groesse(wert: Optional[Wert]) -> Zelle:
    """Feste Stellenzahl -- in einer Spalte steht immer dieselbe Groesse."""
    if wert is None:
        return "–"
    zahl = wert.groesse.in_einheit(wert.einheit)
    return Mathe(rf"{wert.symbol} = {fest(zahl, wert.definition.stellen)}"
                 rf"{wert.einheit.als_latex()}")


def _grad(urteil: NachweisUrteil) -> Zelle:
    """
    Der Erfuellungsgrad -- liess sich der Nachweis nicht fuehren oder gab es
    nichts nachzuweisen, ein Strich wie in _groesse.
    """
    strich = urteil.offen or urteil.ohne_nachweis
    return urteil.gradtext() if strich else Mathe(urteil.gradtext(latex=True))


def nachweistabelle(bauteil: Bauteil) -> TabellenBlock:
    """Je gefuehrtes Urteil eine Zeile, in der Folge von :attr:`Bauteil.zeilen`."""
    return TabellenBlock(
        kopf=NACHWEISKOPF,
        zeilen=[[z.nachweis, z.fall or "–", _groesse(z.widerstand),
                 _groesse(z.einwirkung), _grad(z.urteil)]
                for z in bauteil.zeilen],
        ausrichtung=AUSRICHTUNG,
    )


def hinweise(bauteil: Bauteil) -> List[str]:
    """
    Was unter der Tabelle stehen muss, nach Grund gebuendelt.

    Nur was eine Pruefung ausdruecklich meldet (siehe
    :attr:`NachweisUrteil.hinweis`): ein Widerstand von null erklaert sich
    nicht von selbst. Eine ganze Tragrichtung ohne Bewehrung laesst aber jeden
    ihrer Nachweise aus demselben Grund ausfallen -- sechsmal derselbe Satz
    waere keine Erklaerung, sondern eine Wand.
    """
    nach_grund: Dict[str, List[str]] = {}
    for zeile in bauteil.zeilen:
        if zeile.urteil.hinweis:
            nach_grund.setdefault(zeile.urteil.hinweis, []).append(zeile.bezeichnung)
    return [f"{', '.join(namen)}: {grund}" for grund, namen in nach_grund.items()]


def stiller_hinweis(zeile: Zeile) -> str:
    """
    Ein ausgeschalteter Nachweis, der nicht aufgeht -- als Satz.

    Er steht weder in der Tabelle noch in der Herleitung. Die Begruendung ist
    darum das Einzige, was sagt, woran es fehlt.
    """
    grad = zeile.urteil.gradtext()
    satz = (f"{zeile.bezeichnung}: nicht erfüllt"
            + (f" (α_eff = {grad})" if grad else "")
            + ", ausgeschaltet.")
    return f"{satz} {zeile.urteil.begruendung}".rstrip()


# ===========================================================================
# Ueber der Tabelle
# ===========================================================================


Angaben = Tuple[GleichungBlock, Optional[TabellenBlock]]


def angaben(aufbau: "Aufbau", kennung: str, loesung: Loesung) -> Angaben:
    """
    Was ueber der Nachweistabelle eines Bauteils steht: eine Zeile mit den
    Angaben und eine Tabelle -- bei der Platte ihre Lagen, bei der
    Querschnittsanalyse ihre Staebe und Schubwaende, beim Grundbruch die
    Faktoren der Tragfaehigkeitsformel, bei der Setzung die Schichten mit
    ihrem Anteil, beim Pfahl seine Widerstaende auf Druck und Zug. Die
    stehen erst nach dem Rechnen fest; darum die Loesung.
    Was je Art, sagt :data:`ANGABEN` -- bis 2026-10-25 wurde die Art durch
    Probieren gefunden, ein Register nach dem anderen.
    """
    teil = aufbau.bauteil(kennung)
    je_art = ANGABEN[teil.art.name]
    if je_art is None:
        raise ValueError(f"Die Bauteilart '{teil.art.name}' fuehrt keine Nachweise und hat "
                         f"keine Nachweistabelle.")
    return je_art(teil, loesung)


def _befund(teil, feld: str, loesung: Loesung):
    """Der Befund seines Nachweises in diesem Feld -- ``None``, wenn der Lauf ihn nicht hat."""
    nachweise = teil.im_feld(feld)
    return loesung.befunde.get(nachweise[0].id) if nachweise else None


def _grundbruchangaben(teil, loesung: Loesung) -> Angaben:
    befund = _befund(teil, "grundbruch", loesung)
    return (fundament.angaben(teil.objekt, loesung.werte),
            grundbruch.faktortabelle(befund) if befund is not None else None)


def _durchstanzangaben(teil, loesung: Loesung) -> Angaben:
    befund = _befund(teil, "durchstanzen", loesung)
    return (durchstanzen.angaben(teil.objekt, loesung.werte),
            durchstanzen.kennwerttabelle(befund) if befund is not None else None)


def _setzungsangaben(teil, loesung: Loesung) -> Angaben:
    befund = _befund(teil, "setzung", loesung)
    return (setzung.angaben(teil.objekt, loesung.werte),
            setzung.schichttabelle(teil.objekt, loesung.werte, befund)
            if befund is not None else None)


def _pfahlangaben(teil, loesung: Loesung) -> Angaben:
    aussen = _befund(teil, "pfahl_aussen", loesung)
    innen = _befund(teil, "pfahl_innen", loesung)
    return (pfahluebersicht.angaben(teil.objekt, loesung.werte),
            pfahluebersicht.widerstandstabelle(aussen, innen)
            if aussen is not None or innen is not None else None)


def _mauerwerkangaben(teil, loesung: Loesung) -> Angaben:
    # Ein Urteil der Wand setzt ihren Befund voraus: ihre Nachweise lesen ihn.
    befund = loesung.befunde[teil.objekt.rechnung.id]
    return (mauerwerkuebersicht.angaben(befund),
            mauerwerkuebersicht.wertetabelle(teil.objekt, befund))


def _boeschungsangaben(teil, loesung: Loesung) -> Angaben:
    # Ein Urteil der Böschung setzt ihren Befund voraus: ihr Nachweis liest ihn.
    befund = loesung.befunde[teil.objekt.rechnung.id]
    return boeschung.angaben(befund), boeschung.gleittabelle(befund)


def _erdbebenangaben(teil, loesung: Loesung) -> Angaben:
    befund = _befund(teil, "erdbeben", loesung)
    return (ersatzkraft.angaben(teil.objekt, loesung.werte),
            ersatzkraft.kraefte(befund) if befund is not None and befund.richtungen else None)


#: Je Bauteilart, nach ihrem Namen, was ueber ihrer Tabelle steht. Ein
#: Balkensystem hat keine Nachweise und keine Tabelle -- auch das steht hier
#: (``None``). Dass jede Art hier steht, prueft tests/test_bauteilarten.py;
#: beim Laden ginge es nicht, der Bericht laedt vor den Bauteilarten.
ANGABEN: Dict[str, Optional[Callable[[Any, Loesung], Angaben]]] = {
    "platte": lambda teil, loesung: (plattenangaben(teil.objekt),
                                     bewehrungsuebersicht(teil.objekt, loesung.werte)),
    "querschnittsanalyse": lambda teil, loesung: teil.objekt.angaben(),
    "balkensystem": None,
    "balkensystem3d": None,
    "decke": None,
    "durchstanzen": _durchstanzangaben,
    "fachwerkmodell": None,
    "mauerwerk": _mauerwerkangaben,
    "grundbruch": _grundbruchangaben,
    "setzung": _setzungsangaben,
    "pfahl": _pfahlangaben,
    "boeschung": _boeschungsangaben,
    "erdbeben": _erdbebenangaben,
}


def kennzahlen(aufbau: "Aufbau", kennung: str,
               loesung: Loesung) -> List[Tuple[Kennzahl, Wert]]:
    """
    Die Kennzahlen eines Bauteils mit ihren Werten, wie Zusammenfassung und
    Bericht sie zeigen -- bei der Platte Bewehrungsmass und Distanzhalter, die
    Vergroesserungsfaktoren omega_w und omega_w', die Eckwerte der
    Handrechnung und der Querkraftwiderstand bei N_Ed = 0 (Benutzer,
    2026-10-16). Welche es gibt und wie sie heissen, sagen ihre Erzeuger
    (:attr:`~opencivil.projekt.aufbau.kern.Bauteil.kennzahlen`). Was dieser
    Lauf nicht gerechnet hat, fehlt: ein Teillauf rechnet nur sein Bauteil.
    """
    return [(k, loesung.werte[k.definition.id]) for k in aufbau.bauteil(kennung).kennzahlen
            if k.definition.id in loesung.werte]


def kennzahlentabelle(zeilen: Sequence[Tuple[Kennzahl, Wert]]) -> TabellenBlock:
    """Die Kennzahlen als Tabelle des Berichts: Beschriftung, Zeichen, Wert."""
    return TabellenBlock(
        kopf=["Kennzahl", "Zeichen", "Wert"],
        zeilen=[[k.beschriftung, Mathe(wert.symbol),
                 Mathe(k.text(wert) + wert.einheit.als_latex())]
                for k, wert in zeilen],
        titel="Kennzahlen", ausrichtung="llr")


def schubfluss(aufbau: "Aufbau", kennung: str,
               loesung: Loesung) -> Tuple[Optional[TabellenBlock], List[str]]:
    """
    Der Schubfluss einer Querschnittsanalyse, wie Zusammenfassung und Bericht
    ihn zeigen (Benutzer, 2026-11-27): je Schnitt und Fall eine Zeile mit
    b_i, v und τ -- ohne Ergebnis «–» -- und darunter die Saetze, warum ein
    Schnitt nichts abtrennt oder ein Fall keinen Schubfluss hat
    (:class:`~opencivil.nachweis.qa_schubfluss.SchubflussQA`). Ohne Schnitt
    und Fall nichts, ebenso, was dieser Lauf nicht gerechnet hat.
    """
    sf = aufbau.bauteil(kennung).schubfluss
    befund = loesung.befunde.get(sf.id) if sf is not None else None
    if befund is None:
        return None, []
    saetze = sf.ohne + [f"Lastfall «{name}»: kein Schubfluss. {grund}"
                        for name, grund in befund.gruende.items()]
    if not sf.zeilen:
        return None, saetze

    def zahl(d: WertDef) -> Zelle:
        wert = loesung.werte[d.id]
        return "–" if math.isnan(wert.groesse.si) else Mathe(wert.formatiert())

    return TabellenBlock(
        kopf=["Schnitt", "Lastfall", Mathe(r"b_i\ [\mathrm{mm}]"),
              Mathe(r"v\ [\mathrm{kN/m}]"), Mathe(r"\tau\ [\mathrm{N/mm^2}]")],
        zeilen=[[z.schnitt, z.fall, zahl(z.b_i), zahl(z.v), zahl(z.tau)] for z in sf.zeilen],
        titel="Schubfluss", ausrichtung="llrrr"), saetze


Produkte = Tuple[Optional[TabellenBlock], List[Meldung]]


def produkte(aufbau: "Aufbau", kennung: str, loesung: Loesung) -> Produkte:
    """
    Die Produkte eines Bauteils, wie Zusammenfassung und Bericht sie zeigen
    (Plan vom 2026-11-27): eine Stueckliste mit Massen, Menge und Quelle und
    darunter, was zu ihr zu sagen ist -- rot, was eine Regel des Herstellers
    verletzt. Was je Art, sagt :data:`PRODUKTE`; die meisten Arten haben
    keine. Was dieser Lauf nicht gerechnet hat, fehlt.
    """
    teil = aufbau.bauteil(kennung)
    je_art = PRODUKTE.get(teil.art.name)
    return je_art(teil, loesung) if je_art is not None else (None, [])


def _mauerwerkprodukte(teil, loesung: Loesung) -> Produkte:
    befund = loesung.befunde.get(teil.objekt.rechnung.id)
    return mauerwerkuebersicht.produkttabelle(befund) if befund is not None else (None, [])


#: Je Bauteilart, nach ihrem Namen, woher ihre Produkte kommen. Die Leisten
#: des Durchstanzens stehen in dessen Herleitung, als Vorschlag.
PRODUKTE: Dict[str, Callable[[Any, Loesung], Produkte]] = {
    "mauerwerk": _mauerwerkprodukte,
}


def plattenangaben(qs: Plattenquerschnitt) -> GleichungBlock:
    """
    Beton, Betonstahl, Dicke und betrachtete Breite -- eine Zeile ueber der
    Tabelle.

    Der Betonstahl steht hier einmal, nicht in jeder Zeile der Bewehrung
    (Benutzer, 2026-11-25): eine Platte hat einen fuer alle Lagen und die
    Buegel (:class:`~opencivil.projekt.platte.PlattenEintrag`). Haelt der
    Rechenkern verschiedene, nennt die Zeile alle. Die Breite in y steht nur
    da, wenn sie von der eingegebenen abweicht. Sonst waere es bei jeder
    Platte dieselbe Zahl zweimal.
    """
    buegel = qs.querkraftbewehrung if qs.hat_buegel else None
    stahle = dict.fromkeys([lage.stahl.name for lage in qs.lagen if lage.stahl]
                           + ([buegel.stahl.name] if buegel and buegel.stahl else []))
    stahl = rf"{als_text('Betonstahl ' + ', '.join(stahle))} \qquad " if stahle else ""
    latex = (rf"{als_text('Beton ' + qs.beton.name)} \qquad {stahl}"
             rf"h = {qs.h.als_latex(0, MM)} \qquad "
             rf"b_x = {qs.b.als_latex(0, MM)}")
    if abs(qs.b.si - BREITE_Y_MM / 1000.0) > 1e-9:
        latex += rf" \qquad b_y = {Groesse(BREITE_Y_MM, MM).als_latex(0, MM)}"
    return GleichungBlock(latex=latex, titel="Angaben zur Platte")


def bewehrungsuebersicht(qs: Plattenquerschnitt, werte: Dict[str, Wert]) -> TabellenBlock:
    """
    Überdeckungen und Lagen, wie man die Platte im Schnitt sieht.

    Von oben nach unten gelesen: obere Überdeckung, 4. bis 1. Lage, untere
    Überdeckung. Dieselbe Folge wie in der Eingabemaske -- wer beides
    nebeneinander hat, soll nicht umdenken müssen.

    Grundbewehrung und Zulage stehen in einer Zeile, getrennt durch ``+`` --
    die Lage ist eine Lage, auch wenn sie aus zwei Posten besteht. Daneben
    ihr Querschnitt A_s ueber die Breite ihres Streifens, b_x fuer eine Lage
    in x, b_y fuer eine in y, Grund und Zulage zusammen, aus dem
    Lagenaufbau; den Stahl nennt :func:`plattenangaben` einmal darueber
    (Benutzer, 2026-11-25 -- bis dahin stand er in jeder Zeile). Zuletzt
    die Höhe ihrer Stabachse über der Unterkante, ``h - z`` aus dem
    Lagenaufbau (Benutzer, 2026-10-16); liegen Grund und Zulage verschieden
    hoch, beide, getrennt durch ``/``.
    """
    strich = "–"
    tiefen: Dict[int, List[float]] = {}
    flaechen: Dict[int, float] = {}
    for q in qs.posten:
        if q.z_def.id in werte:
            tiefen.setdefault(q.lage.nummer, []).append(werte[q.z_def.id].groesse.si)
        if q.as_def.id in werte:
            flaechen[q.lage.nummer] = (flaechen.get(q.lage.nummer, 0.0)
                                       + werte[q.as_def.id].groesse.si)

    def flaeche(nummer: int) -> Zelle:
        if nummer not in flaechen:
            return strich
        return Mathe(Groesse.aus_si(flaechen[nummer], MM2).formatiert(0))

    def hoehe(nummer: int) -> Zelle:
        zahlen = [Groesse.aus_si(qs.h.si - z, MM).formatiert(1) for z in tiefen.get(nummer, [])]
        return Mathe(" / ".join(dict.fromkeys(zahlen))) if zahlen else strich

    def menge(posten) -> str:
        if not posten.vorhanden:
            return ""
        durchmesser = rf"\varnothing {posten.durchmesser.formatiert(0)}"
        if posten.ueber_abstand:
            return rf"{durchmesser}@{posten.abstand.formatiert(0)}"
        return rf"{posten.anzahl:g} \times {durchmesser}"

    zeilen: List[List[Zelle]] = [[
        "Überdeckung oben", strich,
        Mathe(qs.ueberdeckung_oben.als_latex(0, MM)), strich, strich]]
    for lage in reversed(qs.lagen):
        posten = [menge(lage.grund), menge(lage.zulage)]
        vorhanden = [t for t in posten if t]
        zeilen.append([
            f"{lage.nummer}. Lage",
            lage.richtung.value,
            Mathe(" + ".join(vorhanden)) if vorhanden else strich,
            flaeche(lage.nummer) if vorhanden else strich,
            hoehe(lage.nummer) if vorhanden else strich,
        ])
    zeilen.append(["Überdeckung unten", strich,
                   Mathe(qs.ueberdeckung_unten.als_latex(0, MM)), strich, strich])

    # Die Bügel stehen am Ende und nicht in der Stapelfolge: sie sitzen über
    # die ganze Höhe und haben darin keinen Platz.
    if qs.hat_buegel:
        b = qs.querkraftbewehrung
        # Kurzform wie bei den Lagen: Durchmesser und die beiden Teilungen,
        # sonst nichts. Der Bügelquerschnitt steht in der Herleitung, wo er
        # auch hergeleitet wird -- in einer Übersicht ist er nur Ballast;
        # seine Spalte A_s bleibt darum leer (Benutzer, 2026-11-25).
        menge_y = (b.abstand_y.formatiert(0) if b.ueber_abstand_y
                   else rf"{b.anzahl_y:g}\,\text{{Stk}}")
        zeilen.append([
            "Querkraftbewehrung",
            "x/y",
            Mathe(rf"\varnothing {b.durchmesser.formatiert(0)}"
                  rf"@{b.abstand_x.formatiert(0)}@{menge_y}"),
            strich,
            strich,
        ])

    return TabellenBlock(
        kopf=["Lage", "Richtung", "Bewehrung", Mathe(r"A_s\ [\mathrm{mm}^2]"),
              "Höhe ab UK [mm]"],
        zeilen=zeilen,
        titel="Bewehrung von oben nach unten",
        ausrichtung="lllrr",
    )
