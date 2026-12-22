"""
opencivil/einwirkungen/werk.py -- ein Gebäude mit seinen Lasten im Rechenwerk.

VERANTWORTUNG:
Was ein Gebäude im Rechenwerk anmeldet: seine Zahlen (:data:`VORGABEN`) --
in der Maske die Kacheln «Ort», «Gebäude», «Dach», «Höhensprung» und «Wind»,
in der Herleitung je ein Kasten -- und die beiden Prozeduren, die daraus
Schnee (:func:`~opencivil.einwirkungen.schnee.rechne`) und Wind
(:func:`~opencivil.einwirkungen.wind.rechne`) rechnen und aufschreiben
(:mod:`~opencivil.einwirkungen.herleitung`, :mod:`~.windherleitung`).

DAS ERGEBNIS:
Je ein Befund (:class:`~opencivil.einwirkungen.schnee.Schneebefund`,
:class:`~opencivil.einwirkungen.wind.Windbefund`) kommt in die Lösung; die
Zeichnung liest ihn dort. Unter dem Gebäude stehen seine Lasten als
Kennzahlen, charakteristisch, dazu die Reduktionsbeiwerte ψ des Schnees --
einen Nachweis führt die App nicht.

ERST PRÜFEN, DANN RECHNEN:
Wie beim Erddruck steht schon beim Bauen fest, ob das Gebäude rechnet und
welche Kennzahlen es gibt (:meth:`Lastgebaeude.vorab`): den Überhang am
Dachrand gibt es nur über 800 m, das Dreieck nur am Höhensprung, den Wind
nur, wo er gewählt ist.
"""

from __future__ import annotations

from typing import Any, Callable, Dict, List, Mapping, Optional, Tuple

from opencivil.core.berechnung import (
    Ausfuehrung, BerechnungsFehler, Eingabebezug, Eingaben, Kennzahlprozedur,
)
from opencivil.core.einheiten import (
    EINHEITSLOS, GRAD, KN, KN_PRO_M, KN_PRO_M2, M, Einheit, Groesse,
)
from opencivil.core.protokoll import Abschnitt, Protokoll
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.core.rechenwerk import Rechenwerk
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.einwirkungen import herleitung, schnee, windherleitung
from opencivil.einwirkungen.schnee import (
    Dach, Dachform, Hoehensprung, Hoehenzuschlag, Schneebefund, Schneefang, Schneeort, Windlage,
    rechne,
)
from opencivil.einwirkungen import wind as wind_kern
from opencivil.einwirkungen.wind import (
    Beiwertwahl, Gelaende, Staudruck, Undichtheit, Windbefund, Windort, Windrechnen,
)
from opencivil.stabwerk.system import Meldung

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


def _gebaeude(wind: Windrechnen) -> Tuple[Feld, ...]:
    """Der Grundriss; wie hoch es ist, zählt nur für den Wind."""
    grundriss = (
        Feld("b", "b", M, T("Breite des Gebäudes längs des Firsts"), 2, beschriftung=T("Breite"),
             schritt=1, hinweis=T("Längs des Firsts, im Schnitt nach hinten")),
        Feld("d", "d", M, T("Tiefe des Gebäudes quer zum First"), 2, beschriftung=T("Tiefe"),
             schritt=1, hinweis=T("Quer zum First, im Schnitt von links nach rechts")),
    )
    if wind is not Windrechnen.MIT:
        return grundriss
    return (*grundriss,
            Feld("h", "h", M, T("Höhe des Gebäudes bis zum höchsten Punkt"), 2, wind_kern.SIA_HOEHE,
                 beschriftung=T("Höhe"), schritt=1,
                 hinweis=T("Vom Boden bis zum höchsten Punkt des Dachs")))


def _wind(wind: Windrechnen, staudruck: Staudruck) -> Tuple[Feld, ...]:
    if wind is not Windrechnen.MIT:
        return ()
    eigener = (Feld("q_p0", "q_{p0}", KN_PRO_M2, T("Referenzwert des Staudrucks"), 2, wind_kern.SIA_WINDKARTE,
                    beschriftung=T("Staudruck"), schritt=0.1,
                    hinweis=T("Aus der Karte der Norm oder aus einer Untersuchung des Orts")),)
    return (*(eigener if staudruck is Staudruck.EIGEN else ()),
            Feld("c_d", "c_d", EINHEITSLOS, T("Dynamischer Faktor"), 2, wind_kern.SIA_C_D,
                 beschriftung=T("Dynamischer Faktor"), schritt=0.05,
                 hinweis=T("Meist 1.0; grösser, wo der Wind ein hohes, schlankes Gebäude zum "
                           "Schwingen bringt")))


#: Die Zahlen eines Gebäudes, je Gruppe eine Kachel der Maske und ein Kasten
#: der Herleitung (:mod:`opencivil.core.vorgaben`) -- je nur, was nach den Wahlen gilt.
VORGABEN = (
    Gruppe(T("Ort"), lambda: (
        Feld("H_M", "H_M", M, T("Meereshöhe des Standorts"), 0, schnee.SIA_KARTE,
             beschriftung=T("Meereshöhe"), schritt=50),
    )),
    Gruppe(T("Gebäude"), _gebaeude, nach=("wind",)),
    Gruppe(T("Dach"), _dach, nach=("dachform",)),
    Gruppe(T("Höhensprung"), _hoehensprung, nach=("hoehensprung",)),
    Gruppe(T("Wind"), _wind, nach=("wind", "staudruck")),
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


class Windrechnung(Kennzahlprozedur):
    """Die Windlast gerechnet und aufgeschrieben, mit dem Staudruck und den Kräften als Kennzahlen."""

    def __init__(self, gebaeude: "Lastgebaeude") -> None:
        self.gebaeude = gebaeude
        basis = f"{gebaeude.id}.wind"
        dazu = self.anlegen(basis)
        dazu("q_p", "q_p", KN_PRO_M2, T("Staudruck am höchsten Punkt"), T("Staudruck des Winds"),
             T("Charakteristisch, über die ganze Höhe gleich"), stellen=2)
        for nr, (beschreibung, kurz, wohin) in enumerate((
                (T("Windkraft quer zum First"), T("Wind quer"),
                 T("Charakteristisch, auf das ganze Gebäude, nach rechts positiv")),
                (T("Windkraft längs des Firsts"), T("Wind längs"),
                 T("Charakteristisch, auf das ganze Gebäude, nach vorn positiv")),
                (T("Windkraft lotrecht"), T("Wind lotrecht"),
                 T("Charakteristisch, auf das ganze Dach: Negativ hebt der Wind es ab"))), start=1):
            dazu(f"Q_{nr}", f"Q_{{k,{nr}}}", KN, beschreibung, kurz, wohin)
        super().__init__(basis, bezuege=[Eingabebezug(k, d.id)
                                         for k, d in gebaeude.definitionen.items()],
                         titel=T("Windlast"), abschnitt=gebaeude.abschnitt())

    def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        befund = self.gebaeude.wind_aus(e.g)
        if not befund.gerechnet:
            # Kommt nicht vor: dieselben Zahlen hat schon das Bauen gerechnet.
            raise BerechnungsFehler(self.id, T("Das Gebäude rechnet nicht, obwohl es beim Bauen "
                                               "rechnete."))
        lasten = {"q_p": befund.q_p,
                  **{f"Q_{i + 1}": befund.groesste(i).Q[i] for i in range(3)}}
        ergebnis: Dict[str, Groesse] = {}
        werte = {kurz: self._belegen(ergebnis, kurz, Groesse(wert, self.d[kurz].einheit).si)
                 for kurz, wert in lasten.items()}
        windherleitung.schreiben(p, befund, self.id, werte,
                                 {k: e[k] for k in self.gebaeude.definitionen})
        return Ausfuehrung(ergebnis, (), befund)


class Lastgebaeude(Rechenobjekt):
    """Ein Gebäude an seinem Ort, fertig für das Rechenwerk."""

    WAS = T("Gebäude")

    def __init__(self, *, name: str, kennung: str, praefix: str, zuschlag: Hoehenzuschlag,
                 windlage: Windlage, dachform: Dachform, schneefang: Schneefang,
                 hoehensprung: Hoehensprung, wind: Windrechnen, staudruck: Staudruck,
                 gelaende: Gelaende, undichtheit: Undichtheit, beiwerte: Beiwertwahl,
                 vorgaben: Mapping[str, Groesse]) -> None:
        """``vorgaben`` je Feld der :data:`VORGABEN` seine Zahl, wie sie eingegeben ist."""
        super().__init__(name, kennung, praefix)
        self.zuschlag, self.windlage = zuschlag, windlage
        self.dachform, self.schneefang = dachform, schneefang
        """Nach der Form richtet sich die Gruppe «Dach» der Vorgaben."""
        self.hoehensprung = hoehensprung
        """Danach richtet sich die Gruppe «Höhensprung»."""
        self.wind, self.staudruck = wind, staudruck
        """Danach richten sich die Höhe des Gebäudes und die Gruppe «Wind»."""
        self.gelaende, self.undichtheit, self.beiwerte = gelaende, undichtheit, beiwerte
        for gruppe in VORGABEN:
            for f in gruppe.fuer(self):
                self.anmelden(f.kurz, *f.vorgabe(self.id, self.abschnitt(), gruppe.titel,
                                                 vorgaben[f.kurz]))
        self.rechnungen: List[Kennzahlprozedur] = []
        """Schnee und Wind -- erst nach :meth:`vorab`, und nur, was rechnet."""

        self.schnee: Optional[Schneebefund] = None
        self.windlast: Optional[Windbefund] = None
        """Was :meth:`vorab` fand -- None, was nicht rechnet; daraus nehmen andere Bauteile ihre Lasten."""

    def abschnitt(self) -> Abschnitt:
        return Abschnitt(T("Schnee und Wind: {name}", name=self.name), self.id, thema=THEMA)

    def vorab(self, werk: Rechenwerk) -> List[Meldung]:
        """
        Was Schnee und Wind zu sagen haben, mit den Zahlen des Rechenwerks
        gerechnet, aber ohne Herleitung. Danach steht fest, was rechnet
        (:attr:`rechnungen`). Erst wenn das Gebäude im Werk steht
        (:meth:`ins_rechenwerk`).
        """
        ids = {kurz: d.id for kurz, d in self.definitionen.items()}
        werte = werk.loese(*ids.values(), ohne_herleitung=True).werte

        def g(kurz: str) -> Groesse:
            return werte[ids[kurz]].groesse

        schneelast = self.schnee_aus(g)
        self.schnee = schneelast if schneelast.gerechnet else None
        self.rechnungen = [Schneerechnung(self, schneelast)] if schneelast.gerechnet else []
        if self.wind is not Windrechnen.MIT:
            return list(schneelast.meldungen)
        windlast = self.wind_aus(g)
        if windlast.gerechnet:
            self.windlast = windlast
            self.rechnungen.append(Windrechnung(self))
        return [*schneelast.meldungen, *windlast.meldungen]

    def schnee_aus(self, g: Callable[[str], Groesse]) -> Schneebefund:
        """Die Schneelast aus den Zahlen ``g(kurzname)``, wie das Rechenwerk sie liefert."""
        return rechne(
            Schneeort(g("H_M").in_einheit(M), self.zuschlag, self.windlage,
                      g("C_T").in_einheit(EINHEITSLOS)), self._dach_aus(g))

    def wind_aus(self, g: Callable[[str], Groesse]) -> Windbefund:
        """Die Windlast aus den Zahlen ``g(kurzname)``, wie das Rechenwerk sie liefert."""
        q_p0 = (g("q_p0").in_einheit(KN_PRO_M2) if self.staudruck is Staudruck.EIGEN
                else float(self.staudruck))
        return wind_kern.rechne(Windort(q_p0, self.gelaende), self._dach_aus(g), g("h").in_einheit(M),
                           g("c_d").in_einheit(EINHEITSLOS), self.undichtheit, self.beiwerte)

    def _dach_aus(self, g: Callable[[str], Groesse]) -> Dach:
        def zahl(kurz: str, einheit: Einheit) -> float:
            return g(kurz).in_einheit(einheit)

        neigungen = tuple(zahl(f.kurz, GRAD) for f in NEIGUNGEN[self.dachform])
        return Dach(self.dachform, zahl("b", M), zahl("d", M), neigungen or (0.0,), self.schneefang,
                    zahl("delta_h", M) if self.hoehensprung is Hoehensprung.MIT else None)


def befunde_von(loesung: Any, gebaeude: Lastgebaeude,
                ) -> Tuple[Optional[Schneebefund], Optional[Windbefund]]:
    """Schnee und Wind eines Gebäudes in einer Lösung -- None, was dort nicht gerechnet ist."""
    befunde = [loesung.befunde.get(r.id) for r in gebaeude.rechnungen]
    return tuple(next((b for b in befunde if isinstance(b, art)), None)
                 for art in (Schneebefund, Windbefund))
