"""
opencivil/projekt/aufbau/fundament.py -- ein Einzel- oder Streifenfundament wird Rechnung.

VERANTWORTUNG:
Aus einem Fundament der App (:mod:`opencivil.projekt.fundament`) das
Fundament des Kerns (:mod:`opencivil.fundament`) mit seinen Nachweisen
(:func:`bauen`) -- und die Eintraege, die es bindet: einen Grundbruch und je
Kombination des Gebrauchs eine Setzung, gebaut mit dem Code ihrer Apps
(:func:`_gebundene_bauen`). Sie stehen in der Herleitung gleich hinter dem
Fundament, in den Apps Grundbruch und Setzung gesperrt, und die Tabelle des
Fundaments zeigt ihre Nachweise mit, je mit dem Auge zu ihrer Herleitung.

DER BAUGRUND:
Die Schichten liegen vom Terrain an untereinander (:class:`Baugrund`). Der
Boden der Schicht unter der Sohle traegt: sein M_E gilt fuer die
Steifigkeit, mit ihm rechnet der Grundbruch. Die Setzung nimmt die
Schichten ab der Sohle. Was die Sohle vor dem Aushub trug, sigma'_v in der
Tiefe t, belastet den Boden wieder (q_W); was die Pressung darueber
hinaus bringt, zum ersten Mal (q_E). Das Grundwasser steht dabei am
hoechsten moeglichen Spiegel t_1: das gibt die kleinere Spannung vor dem
Aushub und so die groessere Setzung.

DIE KRAEFTE AN DER SOHLE:
Je Kombination der Tragsicherheit zwei Kombinationen des Grundbruchs: das
Gewicht G von Fundament und Auflast einmal mit gamma_G,sup, einmal mit
gamma_G,inf (SIA 267:2013, 8.5.2.4) -- massgebend ist die unguenstigere,
und nur sie zeigt die Zusammenfassung (``frage`` der Kombination).
N_Ed = N + gamma_G · G, das Moment mit V · h, T_Ed aus V; am Rechteck b die
kuerzere Seite. Gerechnet sind sie im Kern (:class:`~opencivil.fundament.bauteil.Sohlkraefte`).

DAS KIPPEN:
Prueft das Fundament selbst, nach Typ 1 mit gamma_G,inf,1
(:class:`~opencivil.fundament.baugrund.Kippen`). Der gebundene Grundbruch
rechnet mit den Kombinationen des Typs 2, mit mehr Normalkraft: sein
Kippen laege auf der unsicheren Seite. Er fuehrt es darum nicht; seine
Tabelle zeigt das des Fundaments, und seine Herleitung sagt, warum
(:class:`Bindung`).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import TYPE_CHECKING, Callable, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Eingaben, Prozedur
from opencivil.core.protokoll import Protokoll
from opencivil.core.sprache import T, normstelle, verbunden
from opencivil.fundament.bauteil import (
    REFERENZ_GAMMA_G, REFERENZ_GAMMA_KIPPEN, Fundamentbefund, Kombinationsart, Lastfaktor,
)
from opencivil.fundament.nachweise import klassen, nachweise
from opencivil.geotechnik.fundamentform import Fundamentform
from opencivil.geotechnik.profil import Profil
from opencivil.geotechnik.setzung import Steifigkeit
from opencivil.material.basis import Baustoff
from opencivil.projekt.felder import als_groesse
from opencivil.projekt.fundament import Fundamenteintrag
from opencivil.projekt.grundbruch import GrundbruchEintrag, GrundbruchkombinationEintrag
from opencivil.projekt.lesen import inhalt_pruefen
from opencivil.projekt.meldung import ProjektFehler, ort_unter, ort_von
from opencivil.projekt.setzung import SchichtEintrag, SetzungEintrag

from opencivil.projekt.aufbau import grundbruch, setzung
from opencivil.projekt.aufbau.kern import Aufbau, Bauteil, Gebunden, kennwert, material_von

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart


def felder(name: str, streifen: bool) -> Tuple[str, ...]:
    """
    Die Felder ihrer Nachweise, in der Folge der Herleitung
    (:attr:`~opencivil.projekt.aufbau.Bauteilart.felder`): je Nachweis des
    Kerns, den diese Form fuehren kann, sein Feld hinter dem Namen der Art --
    «einzelfundament_kippen»: jedes Feld gehoert nur einer Art.
    """
    return tuple(f"{name}_{k.FELD}" for k in klassen(streifen))


# ===========================================================================
# Der Baugrund
# ===========================================================================


@dataclass
class Baugrund:
    """
    Die Schichten eines Fundaments als Zahlen (:class:`~opencivil.geotechnik.profil.Profil`),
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


def baugrund_lesen(eintrag: Fundamenteintrag, aufbau: Aufbau, wo: str) -> Baugrund:
    """
    Die Schichten und das Grundwasser des Fundaments: je Schicht ihr Boden,
    das Wasser eine Fluessigkeit. Fehlt eine Schicht oder reichen sie nicht
    unter die Sohle, gibt es nichts zu rechnen -- grau: es fehlt nur etwas.
    """
    if not eintrag.schichten:
        raise ProjektFehler(T("noch keine Schicht – unter «Schichten» eine anlegen"), wo=wo)
    schichten = [(s, material_von(aufbau.baustoffe, s, "boden",
                                  ort_unter(wo, T("Schicht {nummer}", nummer=i)), T("Boden")))
                 for i, s in enumerate(eintrag.schichten, start=1)]
    wasser = material_von(aufbau.baustoffe, eintrag, "wasser", wo, T("Wasser"))

    def si(stoff: Baustoff, kurz: str) -> float:
        return kennwert(aufbau, stoff, kurz).si

    profil = Profil([als_groesse(s, "d").si for s, _ in schichten],
                    [si(b, "gamma") for _, b in schichten], als_groesse(eintrag, "t1").si,
                    si(wasser, "gamma_fl"), gesaettigt=[si(b, "gamma_g") for _, b in schichten])
    t = als_groesse(eintrag, "t").si
    if t >= profil.tiefe:
        raise ProjektFehler(T("die Schichten enden {tiefe:.2f} m unter Terrain, die Sohle liegt "
                              "{t:.2f} m tief – unter «Schichten» eine Schicht anlegen oder "
                              "dicker machen", tiefe=profil.tiefe, t=t), wo=wo)
    return Baugrund(schichten, wasser, profil, t)


# ===========================================================================
# Das Fundament
# ===========================================================================


def bauen(art: "Bauteilart", eintrag: Fundamenteintrag, aufbau: Aufbau) -> Bauteil:
    """
    Das Fundament des Kerns und seine Nachweise, dahinter die Eintraege, die
    es bindet. Der Baugrund (M_E) kommt aus dem Boden unter der Sohle
    (:class:`Baugrund`). Geht die Form nicht auf -- eine Stuetze breiter als
    die Sohle --, ist das falsch, rot, mit den Saetzen des Kerns.

    Das Bauteil steht schon vor seinen gebundenen Eintraegen in den Teilen
    des Aufbaus: so folgen sie ihm in Herleitung und Bericht. Danach wirft
    hier nichts mehr; was an einem gebundenen Eintrag scheitert, haelt nur
    ihn an.
    """
    wo = ort_von(eintrag)
    beton = material_von(aufbau.baustoffe, eintrag, "beton", wo, T("Beton"))
    stahl = material_von(aufbau.baustoffe, eintrag, "stahl", wo, T("Betonstahl"))
    grund = baugrund_lesen(eintrag, aufbau, wo)
    fundament = eintrag.KERN(
        name=eintrag.name, kennung=eintrag.kennung, praefix=f"{art.raum}.{eintrag.kennung}",
        beton=beton, stahl=stahl, vorgaben=eintrag.kernvorgaben(),
        kombinationen=eintrag.lastkombinationen(), boden=grund.boden, **eintrag.wahlen())
    fundament.ins_rechenwerk(aufbau.werk)
    teil = Bauteil(eintrag, art, fundament)
    befund: Fundamentbefund = aufbau.befund_im_aufbau(teil)
    if not befund.bereit:
        raise ProjektFehler(verbunden(befund.meldungen), wo=wo, falsch=True)
    teil.hinweise = list(befund.hinweise)
    for n in nachweise(fundament):
        aufbau.eintragen(teil, f"{art.name}_{n.FELD}", eintrag.kennung, n)
    aufbau.teile[eintrag.kennung] = teil
    _gebundene_bauen(art, eintrag, teil, befund, grund, aufbau)
    return teil


def _gebundene_bauen(art: "Bauteilart", eintrag: Fundamenteintrag, teil: Bauteil,
                     befund: Fundamentbefund, grund: Baugrund, aufbau: Aufbau) -> None:
    """
    Der Grundbruch und je eingeschaltete Kombination des Gebrauchs ihre
    Setzung, je unter der Kennung, die das Fundament vergeben hat -- gebaut
    wie in ihren Apps, angemeldet unter :attr:`Aufbau.gebunden`. Ihre
    Nachweise zeigt die Tabelle des Fundaments mit. Wem noch eine Kennung
    fehlt, der bekommt sie mit der naechsten Tat am Projekt
    (:meth:`~opencivil.projekt.projekt.Projekt.gebundene_vergeben`); bis dahin
    gibt es ihn nicht.
    """
    # Hier und nicht oben: das Paket baut seine Arten aus diesem Modul.
    from opencivil.projekt.aufbau import GRUNDBRUCH, SETZUNG

    kippen = teil.im_feld(f"{art.name}_kippen")

    def binden(seine: "Bauteilart", gebunden, bauen: Callable[[], Bauteil]) -> None:
        aufbau.gebunden[gebunden.kennung] = Gebunden(gebunden, seine.liste, eintrag, art.liste)
        wo = ort_von(gebunden)
        try:
            inhalt_pruefen(gebunden, wo)
            gebaut = aufbau.teile[gebunden.kennung] = bauen()
        except ProjektFehler as fehler:
            aufbau.unfertig(seine.liste, gebunden, wo, fehler,
                            raum=f"{seine.raum}.{gebunden.kennung}")
            return
        teil.mitgezeigt += [n for _, _, n in gebaut.nachweise]

    if eintrag.grundbruch:
        gb = _grundbruch(eintrag, befund, grund)
        binden(GRUNDBRUCH, gb,
               lambda: _grundbruch_bauen(GRUNDBRUCH, gb, eintrag, befund, grund, kippen, aufbau))
    steif = Steifigkeit.STARR if befund.starr else Steifigkeit.SCHLAFF
    for k in eintrag.setzungskombinationen():
        s = _setzung(eintrag, k, befund, grund, steif)
        binden(SETZUNG, s,
               lambda s=s, k=k: _setzung_bauen(SETZUNG, s, eintrag, k, befund, grund, aufbau))


# ===========================================================================
# Der Grundbruch
# ===========================================================================


def _sohle(eintrag: Fundamenteintrag, befund: Fundamentbefund) -> Tuple[float, float, bool]:
    """b und L in m -- b die kuerzere Seite -- und ob b in x liegt; am Streifen L = b."""
    g = befund.geometrie
    if eintrag.STREIFEN:
        return g.B_x, g.B_x, True
    return min(g.B_x, g.B_y), max(g.B_x, g.B_y), g.B_x <= g.B_y


#: Mit welchen Beiwerten das Gewicht im Grundbruch steht -- je Kombination der Tragsicherheit beide.
_GEWICHTE = (Lastfaktor.SUP, Lastfaktor.INF)


def _grundbruchname(fall: str, faktor: Lastfaktor) -> str:
    """Wie eine Kombination des gebundenen Grundbruchs heisst: «LK 1 – ungünstig, γ_G,sup»."""
    return verbunden((fall, faktor.beschriftung), " – ")


def _grundbruch(eintrag: Fundamenteintrag, befund: Fundamentbefund,
                grund: Baugrund) -> GrundbruchEintrag:
    """
    Der Grundbruch, wie das Fundament ihn bindet: sein Boden der unter der
    Sohle, das Gelaende eben, und je Kombination der Tragsicherheit zwei,
    mit gamma_G,sup und gamma_G,inf -- siehe Dateikopf. Die Zahlen in kN und
    kNm, am Streifen je Meter.
    """
    b, L, b_in_x = _sohle(eintrag, befund)
    kombinationen = []
    for fall in befund.faelle:
        if fall.kombination.art is not Kombinationsart.TRAGSICHERHEIT:
            continue
        for faktor in _GEWICHTE:
            s = fall.sohle[faktor]
            M_b, M_L = (s.M_x, s.M_y) if b_in_x else (s.M_y, s.M_x)
            kombinationen.append(GrundbruchkombinationEintrag(
                name=_grundbruchname(fall.name, faktor), N_Ed=s.N / 1e3,
                T_Ed=math.hypot(s.T_x, s.T_y) / 1e3, M_b=M_b / 1e3, M_L=M_L / 1e3))
    return GrundbruchEintrag(
        kennung=eintrag.grundbruch, name=eintrag.name, boden=grund.boden_kennung,
        verhalten=eintrag.verhalten, form=_form(eintrag), abscheren=eintrag.abscheren,
        gamma_phi=eintrag.gamma_phi, gamma_c=eintrag.gamma_c, gamma_cu=eintrag.gamma_cu,
        wasser=eintrag.wasser, b=b, L=L, t1=eintrag.t1, t=eintrag.t,
        delta_faktor=eintrag.delta_faktor, gamma_R=eintrag.gamma_R,
        kombinationen=kombinationen)


def _grundbruch_bauen(art: "Bauteilart", gb: GrundbruchEintrag, eintrag: Fundamenteintrag,
                      befund: Fundamentbefund, grund: Baugrund, kippen: Sequence,
                      aufbau: Aufbau) -> Bauteil:
    """
    Wie in der App Grundbruch, ohne das Kippen: Grundbruch und Gleiten, davor
    die Herkunft (:class:`Bindung`). Das Kippen des Fundaments zeigt die
    Tabelle mit, am Ort, wo es sonst stuende. Die zwei Kombinationen einer
    des Fundaments beantworten eine Frage: die Zusammenfassung zeigt die
    ungünstigere.
    """
    teil, kombinationen = grundbruch.fundament_bauen(
        art, gb, aufbau, naechste_schicht=grund.naechste_schicht())
    fragen = {_grundbruchname(fall.name, faktor): fall.name
              for fall in befund.faelle for faktor in _GEWICHTE}
    kombinationen = [replace(k, frage=fragen.get(k.name)) for k in kombinationen]
    _herkunft(teil, aufbau, eintrag, _grundbruchsaetze(eintrag, grund), _kippsatz(eintrag))
    if kombinationen:
        grundbruch.nachweise_eintragen(teil, kombinationen, aufbau, ("grundbruch", "gleiten"))
    else:
        aufbau.ohne_nachweis(teil, ort_von(gb),
                             T("das Fundament hat keine eingeschaltete Kombination der "
                               "Tragsicherheit"))
    teil.mitgezeigt = list(kippen)
    return teil


def _grundbruchsaetze(eintrag: Fundamenteintrag, grund: Baugrund) -> List[str]:
    saetze = [T("Je Kombination der Tragsicherheit stehen hier zwei: das Gewicht G von Fundament "
                "und Auflast einmal mit γ_G,sup = {sup:.2f}, einmal mit γ_G,inf = {inf:.2f} "
                "({stelle}); massgebend ist die ungünstigere. An der Sohle N_Ed = N + γ_G · G, "
                "zum Moment kommt V · h, und T_Ed kommt aus V. Wie gross sie sind, steht in der "
                "Herleitung des Fundaments.", sup=eintrag.gamma_G_sup, inf=eintrag.gamma_G_inf,
                stelle=normstelle(REFERENZ_GAMMA_G))]
    darueber = grund.anderer_boden_darueber()
    if darueber is not None:
        saetze.append(T("Die seitliche Auflast rechnet der Grundbruch mit dem Boden unter der "
                        "Sohle, «{boden}», auch wo darüber «{darueber}» liegt (nach Vorgabe, "
                        "nicht nachgeschlagen).", boden=grund.boden.name,
                        darueber=darueber.name))
    return saetze


def _kippsatz(eintrag: Fundamenteintrag) -> str:
    return T("Das Kippen prüft das Fundament selbst, nach Typ 1 mit γ_G,inf = {kipp:.2f} "
             "({stelle}). Mit den Kombinationen hier, nach Typ 2 und mit mehr Normalkraft, läge "
             "es auf der unsicheren Seite – darum steht es hier nicht. Die Tabelle zeigt das des "
             "Fundaments.", kipp=eintrag.gamma_G_kipp, stelle=normstelle(REFERENZ_GAMMA_KIPPEN))


# ===========================================================================
# Die Setzung
# ===========================================================================


def _form(eintrag: Fundamenteintrag) -> Fundamentform:
    return Fundamentform.STREIFEN if eintrag.STREIFEN else Fundamentform.RECHTECK


def _pressungen(befund: Fundamentbefund, kombination: str,
                grund: Baugrund) -> Tuple[float, float, float]:
    """
    Die mittlere Pressung der Kombination im Gebrauch und ihre Teile, in
    N/m²: bis zur Spannung vor dem Aushub q_W, der Rest q_E.
    """
    sigma = befund.fall(kombination).sohle[Lastfaktor.GEBRAUCH].sigma_m
    q_W = min(sigma, max(grund.sigma_v, 0.0))
    return sigma, q_W, sigma - q_W


def _setzung(eintrag: Fundamenteintrag, kombination, befund: Fundamentbefund,
             grund: Baugrund, steif: Steifigkeit) -> SetzungEintrag:
    """Die Setzung einer Kombination des Gebrauchs, wie das Fundament sie bindet -- siehe Dateikopf."""
    b, L, _ = _sohle(eintrag, befund)
    _, q_W, q_E = _pressungen(befund, kombination.name, grund)
    return SetzungEintrag(
        kennung=kombination.setzung, name=eintrag.setzungsname(kombination), form=_form(eintrag),
        B=b, L=L, steifigkeit=steif, q_W=q_W / 1e3, q_E=q_E / 1e3, s_zul=eintrag.s_zul,
        schichten=grund.ab_der_sohle())


def _setzung_bauen(art: "Bauteilart", s: SetzungEintrag, eintrag: Fundamenteintrag, kombination,
                   befund: Fundamentbefund, grund: Baugrund, aufbau: Aufbau) -> Bauteil:
    """Wie in der App Setzung, davor die Herkunft (:class:`Bindung`)."""
    teil = setzung.bauen(art, s, aufbau)
    sigma, q_W, q_E = _pressungen(befund, kombination.name, grund)
    saetze = [T("Aus der Kombination «{kombination}» des Gebrauchs: die mittlere Pressung in der "
                "Sohle mit dem Gewicht von Fundament und Auflast, σ = {sigma:.1f} kN/m². Bis zur "
                "wirksamen Spannung, die der Boden in der Tiefe der Sohle vor dem Aushub trug, "
                "σ'_v = {sigma_v:.1f} kN/m², belastet sie ihn wieder, q_W = {q_W:.1f} kN/m²; "
                "der Rest zum ersten Mal, q_E = {q_E:.1f} kN/m². Das Grundwasser steht dabei am "
                "höchsten Spiegel, t_1 = {t1:.2f} m: das gibt die grössere Setzung. Die "
                "Schichten ab der Sohle kommen aus dem Baugrund des Fundaments.",
                kombination=kombination.name, sigma=sigma / 1e3, sigma_v=grund.sigma_v / 1e3,
                q_W=q_W / 1e3, q_E=q_E / 1e3, t1=eintrag.t1)]
    annahmen = [T("Die Ausmitte der Last verkantet das Fundament; die Setzung rechnet mit der "
                  "mittleren Pressung (nach Vorgabe, nicht nachgeschlagen).")]
    hinweise = ([] if s.steifigkeit is Steifigkeit.STARR else
                [T("Das Fundament ist nicht starr, K < 0.1 (Kap. 11.3): die Setzung rechnet "
                   "schlaff, unter der Mitte.")])
    _herkunft(teil, aufbau, eintrag, saetze, *hinweise, annahmen=annahmen)
    return teil


# ===========================================================================
# Die Herkunft
# ===========================================================================


def _herkunft(teil: Bauteil, aufbau: Aufbau, eintrag: Fundamenteintrag, saetze: Sequence[str],
              *hinweise: str, annahmen: Sequence[str] = ()) -> None:
    """Die Herkunft vor den Nachweisen des gebundenen Eintrags (:attr:`Bauteil.vorab`)."""
    objekt = teil.objekt
    bindung = Bindung(f"{objekt.id}.bindung", saetze=[eintrag.herkunft(), *saetze],
                      hinweise=hinweise, annahmen=annahmen,
                      titel=T("Aus dem Fundament «{name}»", name=eintrag.name),
                      abschnitt=objekt.abschnitt)
    aufbau.werk.registriere(bindung)
    teil.vorab.insert(0, bindung.id)


class Bindung(Prozedur):
    """
    Woher ein gebundener Eintrag kommt -- von welchem Fundament, wie seine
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
