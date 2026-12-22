"""
opencivil/projekt/aufbau/bindung.py -- was Fundamente und Stützmauer teilen, die Grundbruch und Setzung binden.

VERANTWORTUNG:
Ein Fundament und eine Stützmauer geben ihre Kräfte an der Sohle an einen
Grundbruch und an Setzungen weiter: Einträge jener Apps, die sie binden
(:mod:`~opencivil.projekt.aufbau.fundament`,
:mod:`~opencivil.projekt.aufbau.stuetzmauer`). Hier steht, was dabei für
beide gilt: der Boden unter der Sohle (:class:`Baugrund`), wie ein
gebundener Eintrag gebaut und angemeldet wird (:func:`binden`), seine
Herkunft vor der Herleitung (:class:`Bindung`), der Grundbruch ohne sein
Kippen (:func:`grundbruch_bauen`) und die Setzung aus der mittleren Pressung
(:func:`wiederbelastung`, :func:`setzung_bauen`). Bis 2026-12-22 stand das
beim Fundament.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import TYPE_CHECKING, Any, Callable, List, Mapping, Optional, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Eingaben, Prozedur
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, verbunden
from opencivil.geotechnik.profil import Profil
from opencivil.geotechnik.setzung import Steifigkeit
from opencivil.material.basis import Baustoff
from opencivil.projekt.felder import als_groesse
from opencivil.projekt.grundbruch import GrundbruchEintrag
from opencivil.projekt.lesen import inhalt_pruefen
from opencivil.projekt.meldung import ProjektFehler, ort_von
from opencivil.projekt.setzung import SchichtEintrag, SetzungEintrag

from opencivil.projekt.aufbau import grundbruch, setzung
from opencivil.projekt.aufbau.kern import Aufbau, Bauteil, Gebunden, kennwert

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart


# ===========================================================================
# Der Baugrund
# ===========================================================================


@dataclass
class Baugrund:
    """
    Die Schichten unter einem Bauteil als Zahlen (:class:`~opencivil.geotechnik.profil.Profil`),
    je mit ihrem Boden, und das Grundwasser -- dazu, wo die Sohle liegt.
    """

    schichten: List[Tuple[SchichtEintrag, Baustoff]]
    wasser: Baustoff
    profil: Profil
    t: float
    """Die Tiefe der Sohle unter Terrain, in m."""

    @property
    def unter_der_sohle(self) -> int:
        """Die Schicht unter der Sohle -- an einer Grenze die untere (:meth:`Profil.schicht_bei`)."""
        return self.profil.schicht_bei(self.t)

    @property
    def boden(self) -> Baustoff:
        """Der Boden unter der Sohle: er traegt."""
        return self.schichten[self.unter_der_sohle][1]

    @property
    def boden_kennung(self) -> str:
        """Seine Kennung im Projekt."""
        return self.schichten[self.unter_der_sohle][0].boden

    @property
    def sigma_v(self) -> float:
        """Die wirksame Spannung in der Tiefe der Sohle vor dem Aushub, in N/m²."""
        return self.profil.sigma_v_wirksam(self.t)

    def ab_der_sohle(self) -> List[SchichtEintrag]:
        """Die Schichten unter der Sohle, die erste von ihr an -- fuer die Setzung."""
        heraus = []
        for i in range(self.unter_der_sohle, len(self.schichten)):
            schicht, _ = self.schichten[i]
            oben, unten = self.profil.grenzen[i]
            heraus.append(SchichtEintrag(name=schicht.name, d=unten - max(oben, self.t),
                                         boden=schicht.boden))
        return heraus

    def naechste_schicht(self) -> Optional[Tuple[float, str]]:
        """
        Wo unter der Sohle ein anderer Boden beginnt -- die Tiefe unter der
        Sohle in m und sein Name --, ``None``, wo keiner kommt: fuer den
        Hinweis des Grundbruchs, wenn der Gleitkoerper hineinreicht.
        """
        unten = self.boden
        for (oben, _), (_, boden) in zip(self.profil.grenzen[self.unter_der_sohle + 1:],
                                         self.schichten[self.unter_der_sohle + 1:]):
            if boden is not unten:
                return oben - self.t, boden.name
        return None

    def anderer_boden_darueber(self) -> Optional[Baustoff]:
        """Ein anderer Boden als der unter der Sohle, der darueber liegt -- oder keiner."""
        return next((boden for i, (_, boden) in enumerate(self.schichten)
                     if i < self.unter_der_sohle and boden is not self.boden), None)


def baugrund(schichten: Sequence[Tuple[Any, Baustoff]], wasser: Baustoff, *, t: float,
             t1: float, aufbau: Aufbau) -> Baugrund:
    """Der Baugrund aus den Schichten ab dem Terrain, je mit ihrem Boden; ``t`` und ``t1`` in m."""
    def si(stoff: Baustoff, kurz: str) -> float:
        return kennwert(aufbau, stoff, kurz).si

    profil = Profil([als_groesse(s, "d").si for s, _ in schichten],
                    [si(b, "gamma") for _, b in schichten], t1, si(wasser, "gamma_fl"),
                    gesaettigt=[si(b, "gamma_g") for _, b in schichten])
    return Baugrund(list(schichten), wasser, profil, t)


# ===========================================================================
# Binden
# ===========================================================================


def binden(art: "Bauteilart", eintrag: Any, teil: Bauteil, seine: "Bauteilart", gebunden: Any,
           bauen: Callable[[], Bauteil], aufbau: Aufbau) -> None:
    """
    Den Eintrag ``gebunden`` der Art ``seine`` bauen, wie in seiner App, und
    unter :attr:`Aufbau.gebunden` anmelden. Seine Nachweise zeigt die Tabelle
    des Bauteils ``teil`` mit; was an ihm scheitert, haelt nur ihn an.
    """
    aufbau.gebunden[gebunden.kennung] = Gebunden(gebunden, seine.liste, eintrag, art.liste)
    wo = ort_von(gebunden)
    try:
        inhalt_pruefen(gebunden, wo)
        gebaut = aufbau.teile[gebunden.kennung] = bauen()
    except ProjektFehler as fehler:
        aufbau.unfertig(seine.liste, gebunden, wo, fehler, raum=f"{seine.raum}.{gebunden.kennung}")
        return
    teil.mitgezeigt += [n for _, _, n in gebaut.nachweise]


def herkunft(teil: Bauteil, aufbau: Aufbau, eintrag: Any, saetze: Sequence[str], *,
             hinweise: Sequence[str] = (), annahmen: Sequence[str] = ()) -> None:
    """Die Herkunft vor den Nachweisen des gebundenen Eintrags (:attr:`Bauteil.vorab`)."""
    objekt = teil.objekt
    bindung = Bindung(f"{objekt.id}.bindung", saetze=[eintrag.herkunft(), *saetze],
                      hinweise=hinweise, annahmen=annahmen, titel=eintrag.aus(),
                      abschnitt=objekt.abschnitt)
    aufbau.werk.registriere(bindung)
    teil.vorab.insert(0, bindung.id)


class Bindung(Prozedur):
    """
    Woher ein gebundener Eintrag kommt -- von welchem Bauteil, wie seine
    Zahlen daraus folgen und, beim Grundbruch, warum das Kippen fehlt. Sie
    rechnet nichts: die Zahlen stehen fest, bevor er gebaut wird. Vorbild ist
    :class:`~opencivil.stabwerk.stellen.Stellenherleitung`.
    """

    def __init__(self, id: str, *, saetze: Sequence[str], hinweise: Sequence[str] = (),
                 annahmen: Sequence[str] = (), **angaben) -> None:
        super().__init__(id, ausgaben=[], bezuege=[], **angaben)
        self.saetze, self.hinweise, self.annahmen = list(saetze), list(hinweise), list(annahmen)

    def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        p.titel(self.titel)
        p.text(verbunden(self.saetze))
        for satz in self.hinweise:
            p.hinweis(satz)
        for satz in self.annahmen:
            p.annahme(satz)
        return Ausfuehrung({})


# ===========================================================================
# Grundbruch und Setzung
# ===========================================================================


def grundbruch_bauen(art: "Bauteilart", gb: GrundbruchEintrag, eintrag: Any, grund: Baugrund,
                     aufbau: Aufbau, *, fragen: Mapping[str, str], saetze: Sequence[str],
                     kippsatz: str, kippen: Sequence, ohne: str) -> Bauteil:
    """
    Wie in der App Grundbruch, ohne das Kippen: Grundbruch und Gleiten, davor
    die Herkunft (:class:`Bindung`). Das Kippen des Bauteils zeigt die
    Tabelle mit, am Ort, wo es sonst stuende. ``fragen`` sagt je Kombination,
    welche Frage sie beantwortet: von mehreren zur selben zeigt die
    Zusammenfassung die ungünstigere. ``ohne`` steht da, wo es keine
    Kombination gibt.
    """
    teil, kombinationen = grundbruch.fundament_bauen(
        art, gb, aufbau, naechste_schicht=grund.naechste_schicht())
    kombinationen = [replace(k, frage=fragen.get(k.name)) for k in kombinationen]
    darueber = grund.anderer_boden_darueber()
    seitlich = [] if darueber is None else [
        T("Die seitliche Auflast rechnet der Grundbruch mit dem Boden unter der Sohle, «{boden}», "
          "auch wo darüber «{darueber}» liegt (nach Vorgabe, nicht nachgeschlagen).",
          boden=grund.boden.name, darueber=darueber.name)]
    herkunft(teil, aufbau, eintrag, [*saetze, *seitlich], hinweise=[kippsatz])
    if kombinationen:
        grundbruch.nachweise_eintragen(teil, kombinationen, aufbau, ("grundbruch", "gleiten"))
    else:
        aufbau.ohne_nachweis(teil, ort_von(gb), ohne)
    teil.mitgezeigt = list(kippen)
    return teil


def wiederbelastung(sigma: float, grund: Baugrund) -> Tuple[float, float]:
    """
    Die mittlere Pressung in ihre Teile, in N/m²: bis zur Spannung vor dem
    Aushub q_W -- sie belastet den Boden wieder --, der Rest q_E.
    """
    q_W = min(sigma, max(grund.sigma_v, 0.0))
    return q_W, sigma - q_W


def setzung_bauen(art: "Bauteilart", s: SetzungEintrag, eintrag: Any, aufbau: Aufbau,
                  saetze: Sequence[str], nicht_starr: str) -> Bauteil:
    """Wie in der App Setzung, davor die Herkunft; ``nicht_starr`` der Hinweis, wo sie schlaff rechnet."""
    teil = setzung.bauen(art, s, aufbau)
    herkunft(teil, aufbau, eintrag, saetze,
             hinweise=[] if s.steifigkeit is Steifigkeit.STARR else [nicht_starr],
             annahmen=[T("Die Ausmitte der Last verkantet das Fundament; die Setzung rechnet mit "
                         "der mittleren Pressung (nach Vorgabe, nicht nachgeschlagen).")])
    return teil
