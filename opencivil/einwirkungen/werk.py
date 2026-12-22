"""
opencivil/einwirkungen/werk.py -- ein Gebäude mit seinen Lasten im Rechenwerk.

VERANTWORTUNG:
Was ein Gebäude im Rechenwerk anmeldet: seine Zahlen (:data:`VORGABEN`) --
in der Maske die Kacheln «Ort», «Gebäude», «Dach» und «Höhensprung», in der
Herleitung je ein Kasten -- und die Prozedur, die daraus die Schneelast
rechnet (:func:`~opencivil.einwirkungen.schnee.rechne`) und aufschreibt
(:mod:`~opencivil.einwirkungen.herleitung`).

DAS ERGEBNIS:
Der Befund (:class:`~opencivil.einwirkungen.schnee.Schneebefund`) kommt in
die Lösung; die Zeichnung liest ihn dort. Unter dem Gebäude stehen seine
Lasten als Kennzahlen, charakteristisch, dazu die Reduktionsbeiwerte ψ --
einen Nachweis führt die App nicht.

ERST PRÜFEN, DANN RECHNEN:
Wie beim Erddruck steht schon beim Bauen fest, ob das Gebäude rechnet und
welche Kennzahlen es gibt (:meth:`Lastgebaeude.vorab`): den Überhang am
Dachrand gibt es nur über 800 m, das Dreieck nur am Höhensprung.
"""

from __future__ import annotations

from typing import Any, Callable, Dict, Mapping, Optional, Tuple

from opencivil.core.berechnung import (
    Ausfuehrung, BerechnungsFehler, Eingabebezug, Eingaben, Kennzahlprozedur,
)
from opencivil.core.einheiten import (
    EINHEITSLOS, GRAD, KN_PRO_M, KN_PRO_M2, M, Einheit, Groesse,
)
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.rechenwerk import Rechenwerk
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.einwirkungen import herleitung, schnee
from opencivil.einwirkungen.schnee import (
    Dach, Dachform, Hoehensprung, Hoehenzuschlag, Schneebefund, Schneefang, Schneeort, Windlage,
    rechne,
)

#: Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
THEMA = T("Schnee und Wind")


def _neigung(kurz: str, zeichen: str, beschreibung: str, beschriftung: str) -> Feld:
    return Feld(kurz, zeichen, GRAD, beschreibung, 1, schnee.SIA_DACHFORM,
                beschriftung=beschriftung, schritt=5, hinweis=T("Gegen die Waagrechte"))


#: Je Form des Dachs die Felder seiner Neigung, von links nach rechts.
NEIGUNGEN = {
    Dachform.FLACH: (),
    Dachform.SATTEL: (
        _neigung("alpha_1", r"\alpha_1", T("Neigung der linken Dachseite"), T("Neigung links")),
        _neigung("alpha_2", r"\alpha_2", T("Neigung der rechten Dachseite"), T("Neigung rechts")),
    ),
    Dachform.PULT: (_neigung("alpha", r"\alpha", T("Neigung des Pultdachs"), T("Neigung")),),
}


def _dach(dachform: Dachform) -> Tuple[Feld, ...]:
    """Die Neigungen nach der Form und, wie viel Wärme durch das Dach geht."""
    return (*NEIGUNGEN[dachform],
            Feld("C_T", "C_T", EINHEITSLOS, T("Thermischer Beiwert"), 2, schnee.SIA_THERMISCH,
                 beschriftung=T("Thermischer Beiwert"), schritt=0.1,
                 hinweis=T("Im Allgemeinen 1.0; kleiner nur, wo viel Wärme durch das Dach den "
                           "Schnee schmilzt")))


def _hoehensprung(hoehensprung: Hoehensprung) -> Tuple[Feld, ...]:
    if hoehensprung is not Hoehensprung.MIT:
        return ()
    return (Feld("delta_h", r"\Delta h", M, T("Höhenunterschied zum höheren Bau"), 2,
                 schnee.SIA_SPRUNG, beschriftung=T("Höhenunterschied"), schritt=0.5,
                 hinweis=T("Von diesem Dach bis zum Dachrand des höheren Baus")),)


#: Die Zahlen eines Gebäudes, je Gruppe eine Kachel der Maske und ein Kasten
#: der Herleitung (:mod:`opencivil.core.vorgaben`) -- je nur, was nach den Wahlen gilt.
VORGABEN = (
    Gruppe(T("Ort"), lambda: (
        Feld("H_M", "H_M", M, T("Meereshöhe des Standorts"), 0, schnee.SIA_KARTE,
             beschriftung=T("Meereshöhe"), schritt=50),
    )),
    Gruppe(T("Gebäude"), lambda: (
        Feld("b", "b", M, T("Breite des Gebäudes längs des Firsts"), 2, beschriftung=T("Breite"),
             schritt=1, hinweis=T("Längs des Firsts, im Schnitt nach hinten")),
        Feld("d", "d", M, T("Tiefe des Gebäudes quer zum First"), 2, beschriftung=T("Tiefe"),
             schritt=1, hinweis=T("Quer zum First, im Schnitt von links nach rechts")),
    )),
    Gruppe(T("Dach"), _dach, nach=("dachform",)),
    Gruppe(T("Höhensprung"), _hoehensprung, nach=("hoehensprung",)),
)


class Schneerechnung(Kennzahlprozedur):
    """
    Die Schneelast gerechnet und aufgeschrieben. Ihre Kennzahlen stehen
    unter derselben Kennung in der Herleitung; welche es gibt, sagt der
    ``befund``, den das Bauen schon gerechnet hat (:meth:`Lastgebaeude.vorab`).
    """

    def __init__(self, gebaeude: "Lastgebaeude", befund: Schneebefund) -> None:
        self.gebaeude = gebaeude
        basis = f"{gebaeude.id}.schnee"
        dazu = self.anlegen(basis)
        dazu("s_k", "s_k", KN_PRO_M2, T("Schneelast auf waagrechtem Gelände"),
             T("Schneelast auf dem Gelände"), T("Charakteristisch, aus der Bezugshöhe h_0"),
             stellen=2)
        for i, seite in enumerate(befund.seiten):
            dazu(f"q_{seite.kurz}", herleitung.zeichen("q", befund, i), KN_PRO_M2,
                 T("Schneelast: {seite}", seite=seite.name), T("Schnee: {seite}", seite=seite.name),
                 T("Charakteristisch, gleichmässig, je m² Grundriss"), stellen=2)
        if befund.sprung is not None:
            dazu("q_max", r"q_{k,\max}", KN_PRO_M2, T("Schneelast am Höhensprung"),
                 T("Schnee am Höhensprung"),
                 T("Charakteristisch, an der Wand des höheren Baus, samt dem Dreieck"), stellen=2)
            dazu("l_s", "l_s", M, T("Länge des Dreiecks am Höhensprung"),
                 T("Länge des Dreiecks"), T("So weit vom höheren Bau weg liegt mehr Schnee"),
                 stellen=2)
        if befund.ueberhang is not None:
            dazu("Q_U", r"Q_{k,\mathrm{U}}", KN_PRO_M, T("Schneeüberhang am Dachrand"),
                 T("Schneeüberhang"),
                 T("Charakteristisch, als Linienlast am Rand auskragender Dachteile"), stellen=2)
        for i in range(len(befund.psi)):
            dazu(f"psi_{i}", rf"\psi_{i}", EINHEITSLOS,
                 herleitung.PSI_NAMEN[i], herleitung.PSI_NAMEN[i], herleitung.PSI_WOFUER[i],
                 stellen=2)
        super().__init__(basis, bezuege=[Eingabebezug(k, d.id)
                                         for k, d in gebaeude.definitionen.items()],
                         titel=T("Schneelast"), abschnitt=gebaeude.abschnitt())

    def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        befund = self.gebaeude.schnee_aus(e.g)
        if not befund.gerechnet:
            # Kommt nicht vor: dieselben Zahlen hat schon das Bauen gerechnet.
            raise BerechnungsFehler(self.id, T("Das Gebäude rechnet nicht, obwohl es beim Bauen "
                                               "rechnete."))
        lasten = {"s_k": befund.s_k, **{f"q_{s.kurz}": s.q for s in befund.seiten},
                  **{f"psi_{i}": wert for i, wert in enumerate(befund.psi)}}
        if befund.sprung is not None:
            lasten |= {"q_max": befund.sprung.q_max, "l_s": befund.sprung.l_s}
        if befund.ueberhang is not None:
            lasten["Q_U"] = befund.ueberhang.Q
        ergebnis: Dict[str, Groesse] = {}
        werte = {kurz: self._belegen(ergebnis, kurz, Groesse(wert, self.d[kurz].einheit).si)
                 for kurz, wert in lasten.items()}
        herleitung.schreiben(p, befund, self.id, werte, e)
        return Ausfuehrung(ergebnis, (), befund)


class Lastgebaeude(Rechenobjekt):
    """Ein Gebäude an seinem Ort, fertig für das Rechenwerk."""

    WAS = T("Gebäude")

    def __init__(self, *, name: str, kennung: str, praefix: str, zuschlag: Hoehenzuschlag,
                 windlage: Windlage, dachform: Dachform, schneefang: Schneefang,
                 hoehensprung: Hoehensprung, vorgaben: Mapping[str, Groesse]) -> None:
        """``vorgaben`` je Feld der :data:`VORGABEN` seine Zahl, wie sie eingegeben ist."""
        super().__init__(name, kennung, praefix)
        self.zuschlag, self.windlage = zuschlag, windlage
        self.dachform, self.schneefang = dachform, schneefang
        """Nach der Form richtet sich die Gruppe «Dach» der Vorgaben."""
        self.hoehensprung = hoehensprung
        """Danach richtet sich die Gruppe «Höhensprung»."""
        for gruppe in VORGABEN:
            for f in gruppe.fuer(self):
                self.anmelden(f.kurz, *f.vorgabe(self.id, self.abschnitt(), gruppe.titel,
                                                 vorgaben[f.kurz]))
        self.rechnung: Optional[Schneerechnung] = None
        """Die Prozedur, die rechnet -- erst nach :meth:`vorab`, und nur, wenn das Gebäude rechnet."""

    def abschnitt(self) -> Abschnitt:
        return Abschnitt(T("Schnee und Wind: {name}", name=self.name), self.id, thema=THEMA)

    def vorab(self, werk: Rechenwerk) -> Schneebefund:
        """
        Die Schneelast, wie das Rechenwerk sie rechnen wird, mit seinen
        Zahlen, aber ohne Herleitung. Rechnet sie, steht danach die
        Rechnung fest (:attr:`rechnung`). Erst wenn das Gebäude im Werk
        steht (:meth:`ins_rechenwerk`).
        """
        ids = {kurz: d.id for kurz, d in self.definitionen.items()}
        werte = werk.loese(*ids.values(), ohne_herleitung=True).werte
        befund = self.schnee_aus(lambda kurz: werte[ids[kurz]].groesse)
        if befund.gerechnet:
            self.rechnung = Schneerechnung(self, befund)
        return befund

    def schnee_aus(self, g: Callable[[str], Groesse]) -> Schneebefund:
        """Die Schneelast aus den Zahlen ``g(kurzname)``, wie das Rechenwerk sie liefert."""
        def zahl(kurz: str, einheit: Einheit) -> float:
            return g(kurz).in_einheit(einheit)

        neigungen = tuple(zahl(f.kurz, GRAD) for f in NEIGUNGEN[self.dachform])
        return rechne(
            Schneeort(zahl("H_M", M), self.zuschlag, self.windlage, zahl("C_T", EINHEITSLOS)),
            Dach(self.dachform, zahl("b", M), zahl("d", M), neigungen or (0.0,), self.schneefang,
                 zahl("delta_h", M) if self.hoehensprung is Hoehensprung.MIT else None))


def befund_von(loesung: Any, gebaeude: Lastgebaeude) -> Optional[Schneebefund]:
    """Der Befund eines Gebäudes in einer Lösung -- None, solange es nicht gerechnet ist."""
    return loesung.befunde.get(gebaeude.rechnung.id)
