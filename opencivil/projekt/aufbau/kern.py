"""
opencivil/projekt/aufbau/kern.py -- was alle Bauteilarten beim Bauen teilen.

VERANTWORTUNG:
Der :class:`Aufbau`, in dem das Gebaute nach Feld und Kennung liegt, das
:class:`Bauteil` mit seinen Nachweisen und Zielen, und was mehr als eine
Bauteilart braucht: die Baustoffe aus den Materialien
(:func:`baustoff_bauen`, :func:`material`, :func:`ueberschreibungen_setzen`),
die beiden Stahlspannungen (:func:`spannungsnachweise`) und den Knickfall
(:func:`knickfall`) -- Platte und gezeichneter Querschnitt rufen dieselben.

Was nur eine Art braucht, steht bei ihr: :mod:`~opencivil.projekt.aufbau.platte`,
:mod:`~opencivil.projekt.aufbau.querschnittsanalyse`,
:mod:`~opencivil.projekt.aufbau.balkensystem`,
:mod:`~opencivil.projekt.aufbau.durchstanzen`,
:mod:`~opencivil.projekt.aufbau.mauerwerk`,
:mod:`~opencivil.projekt.aufbau.grundbruch`,
:mod:`~opencivil.projekt.aufbau.setzung`,
:mod:`~opencivil.projekt.aufbau.pfahl` und
:mod:`~opencivil.projekt.aufbau.boeschung`. Bis 2026-10-17 stand alles in
einer Datei ``aufbau.py`` von ueber tausend Zeilen.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import (
    TYPE_CHECKING, Any, Callable, Dict, Iterable, List, Mapping, NamedTuple, Optional, Sequence,
    Tuple, Type, Union,
)

from opencivil.core.berechnung import Kennzahlprozedur
from opencivil.core.einheiten import GRAD, KN_PRO_M3, KPA, Groesse
from opencivil.core.nachweis import Nachweis, NachweisUrteil, Sammlung
from opencivil.core.rechenwerk import Rechenwerk
from opencivil.core.wert import Kennzahl
from opencivil.material.arten import MATERIALARTEN, keines
from opencivil.material.basis import Baustoff
from opencivil.nachweis.knicken import Knickfall
from opencivil.nachweis.spannungsbegrenzung import Spannungsbegrenzung, Stahlspannungsort
from opencivil.nachweis.spannungsgrenzen import (
    GrenzeAusRissbreite, GrenzeGegenFliessen, Spannungsgrenze,
)
from opencivil.nachweis.kennzahlen import Plattenkennzahlen
from opencivil.querschnitt.gesetzwahl import Rechenwahl
from opencivil.querschnitt.platte import Plattenquerschnitt
from opencivil.projekt.eintraege import (
    Gebrauchsliste, KnickEintrag, MaterialEintrag, SpannungsfallEintrag, abgeleiteter_fallname,
)
from opencivil.einwirkungen.kombinationen import Grenzzustand
from opencivil.geotechnik.fundament import Fundament
from opencivil.geotechnik.verhalten import Festigkeit, Verhalten, fehlende_festigkeit
from opencivil.geotechnik.setzung import Setzungsfundament
from opencivil.pfahl.pfahl import Pfahl
from opencivil.projekt.felder import als_groesse
from opencivil.projekt.lesen import inhalt_pruefen
from opencivil.projekt.meldung import ProjektFehler, ort_von
from opencivil.projekt.materialfelder import stoffe_des_felds, wirkt
from opencivil.stabwerk.rechnung import Balkensystem
from opencivil.stabwerk.rechnung import Balkensystem3d
from opencivil.decke.werk import Deckensystem
from opencivil.fachwerkmodell.werk import Fachwerksystem
from opencivil.boeschung.werk import Boeschungsobjekt
from opencivil.core.sprache import T
from opencivil.mauerwerk.werk import Mauerwerkswand

if TYPE_CHECKING:
    from opencivil.projekt.aufbau import Bauteilart
    from opencivil.projekt.projekt import Projekt


# ===========================================================================
# Aufbau
# ===========================================================================


class Warnung(NamedTuple):
    """
    Ein Hinweis aus dem Aufbau: ``raum`` ist der Namensraum des Eintrags, dem
    er gilt -- «querschnitt.q1» --, ``text`` der Satz. Am Namensraum grenzt
    die Oberflaeche ihn ein wie alles andere: unter «Aktuelle Seite» stehen
    die Hinweise des gewaehlten Eintrags, unter «Gesamt» alle ausser denen
    der Sandboxen. Bis 2026-11-20 standen alle ueber jeder Herleitung -- mit
    der Sandbox auch ihr «noch nichts gezeichnet», in jedem Projekt.
    """

    raum: str
    text: str


#: Woher ein Aufbau einen Befund nimmt, den ein frueherer schon gerechnet hat
#: (:attr:`Aufbau.vorrat`): die Kennung des Bauteils und was den Befund rechnet
#: hinein, der Befund heraus -- der gemerkte oder der gerechnete.
Befundquelle = Callable[[str, Callable[[], Any]], Any]


@dataclass
class Aufbau:
    """Was beim Zusammenbauen eines Projekts entsteht."""

    werk: Rechenwerk
    schnell: bool = False
    """Fuer die Bewehrungssuche gebaut -- siehe :func:`~opencivil.projekt.aufbau.aufbauen`."""

    teile: Dict[str, "Bauteil"] = field(default_factory=dict)
    """
    Jedes Bauteil nach Kennung, in der Reihenfolge von
    :data:`~opencivil.projekt.aufbau.BAUTEILE` und der Beschreibung.
    """

    baustoffe: Dict[str, Baustoff] = field(default_factory=dict)
    kennzahlen: Dict[str, Plattenkennzahlen] = field(default_factory=dict)
    """Die Kennzahlen je Platte mit x-Bewehrung -- immer gerechnet."""

    spannungsfaelle: Dict[str, List[Tuple["SpannungsfallEintrag", Rechenwahl]]] = field(
        default_factory=dict)
    """
    Je Platte die Auswertungen am Querschnitt -- als Beschreibung, nicht als
    Nachweis, jede mit ihrer Wahl am Bauteil. Sie laufen nicht im Rechenwerk:
    sie haben kein Ziel, das jemand anderes brauchen koennte, und nichts
    haengt von ihnen ab.
    """

    unfertige: Dict[str, "Unfertiges"] = field(default_factory=dict)
    """
    Je Bauteil oder Material, dem noch etwas fehlt, was: eine
    Querschnittsanalyse ohne Zeichnung, eine Platte ohne Bewehrung, ein
    Pfahl ohne Schicht, ein Wert, den der Kern abweist (:meth:`unfertig`).
    Es wird nicht gebaut, aber wer auf es zeigt, soll hoeren, was ihm fehlt,
    und nicht, es gebe es nicht.
    """

    warnungen: List[Warnung] = field(default_factory=list)
    """Was beim Aufbau auffiel, je Eintrag (:meth:`warnen`)."""

    befunde: Dict[str, Any] = field(default_factory=dict)
    """Was :meth:`befund_im_aufbau` schon geholt hat, je Bauteil."""

    vorrat: Optional[Befundquelle] = None
    """
    Woher :meth:`befund_im_aufbau` einen Befund nimmt, den ein frueherer
    Aufbau gerechnet hat, solange das Bauteil und was es liest dasselbe ist
    -- der Dienst merkt ihn sich zwischen zwei Anfragen
    (:meth:`~opencivil.web.speicher.Lauf.befund`). Ohne rechnet jeder
    Aufbau ihn neu.
    """

    gebunden: Dict[str, "Gebunden"] = field(default_factory=dict)
    """
    Je Kennung die Eintraege, die ein Bauteil bindet: Grundbruch und
    Setzungen eines Fundaments (:class:`Gebunden`) -- gebaut wie jedes
    andere, unter :attr:`teile`, oder unfertig, unter :attr:`unfertige`.
    """

    # -- Die Objekte je Bauteilart: Sichten auf die Bauteile --------------
    #
    # Bis 2026-10-25 legte jede Baufunktion ihr Objekt ein zweites Mal ab, in
    # einem Woerterbuch je Art. Jetzt steht es nur im Bauteil.

    def befund_im_aufbau(self, teil: "Bauteil") -> Any:
        """
        Der Befund der Rechnung eines Bauteils, schon beim Bauen -- ohne
        Herleitung, einmal je Aufbau und mit :attr:`vorrat` auch ueber ihn
        hinaus: fuer ein Bauteil, das aus dem Ergebnis eines anderen seine
        Nachweise baut, eine Analyse aus den Stellen eines Balkensystems
        (:mod:`~opencivil.projekt.aufbau.aus_system`). ``None``, wenn sie
        keinen hinterlaesst. Die Herleitung schreibt der Lauf, der das andere
        Bauteil rechnet; jeder Lauf ist frisch
        (:meth:`~opencivil.core.rechenwerk.Rechenwerk.loese`).

        Bis 2026-12-03 rechnete jede Anfrage ihn vor, auch wenn sich nichts
        geaendert hatte -- im Pruefprojekt «jeder Nachweis» 118 von 296 ms des
        Aufbaus (Benutzer: «Ergebnis merken»).
        """
        if teil.kennung not in self.befunde:
            ziel = teil.objekt.rechnung.id

            def rechnen() -> Any:
                return self.werk.loese(ziel, ohne_herleitung=True).befunde.get(ziel)

            self.befunde[teil.kennung] = (rechnen() if self.vorrat is None
                                          else self.vorrat(teil.kennung, rechnen))
        return self.befunde[teil.kennung]

    def warnen(self, raum: str, text: str) -> None:
        """Ein Hinweis zum Eintrag mit dem Namensraum ``raum`` (:class:`Warnung`)."""
        self.warnungen.append(Warnung(raum, text))

    def unfertig(self, liste: str, eintrag: Any, wo: str, fehler: ProjektFehler, *,
                 raum: str) -> None:
        """
        Ein Bauteil oder Material, dem noch etwas fehlt: es rechnet nicht,
        das Projekt schon, und ein Hinweis sagt, was fehlt -- ein unfertiger
        Zustand ist kein Fehler des Projekts (Benutzer, 2026-11-19). Bis
        dahin hielten eine Platte ohne Bewehrung, ein Pfahl ohne Schicht und
        eine halbfertige Zeichnung alles auf. ``liste`` ist seine Liste im
        Projekt; ``fehler``, was die Baufunktion geworfen hat
        (:func:`~opencivil.projekt.aufbau.aufbauen`): sein Grund an der Stelle
        ``wo`` (:meth:`~opencivil.projekt.meldung.ProjektFehler.grund_bei`) und
        ob er falsch ist; ``raum`` sein Namensraum, «beton.b1».
        """
        name = getattr(eintrag, "anzeigename", eintrag.name)
        grund = fehler.grund_bei(wo)
        self.unfertige[eintrag.kennung] = Unfertiges(liste, name, wo, grund, fehler.falsch,
                                                       eintrag, fehler.form)
        self.warnen(raum, T("{wo}: {grund} → nichts zu rechnen.", wo=wo, grund=grund))

    def ohne_nachweis(self, teil: "Bauteil", wo: str, grund: str) -> None:
        """
        Ein Bauteil, das gebaut ist, dem aber fuer jeden Nachweis noch etwas
        fehlt -- eine Kombination, eine Schicht. Wie :meth:`unfertig` kein
        Fehler: ``grund`` steht in der Zusammenfassung an seiner Stelle (bis
        2026-11-19 dort nur «Kein Nachweis gerechnet.») und als Warnung in der
        Herleitung. Ein Satzteil ohne Punkt.
        """
        teil.ohne_nachweis = grund
        self.warnen(teil.raum, T("{wo}: {grund} → kein Nachweis.", wo=wo, grund=grund))

    def objekte(self, art: str) -> Dict[str, Any]:
        """
        Die gebauten Objekte einer Bauteilart nach Kennung -- ``art`` ist ihr
        Name. Einen Namen, den keine Art traegt, meldet sie, statt still ein
        leeres Verzeichnis zu geben.
        """
        # Hier und nicht oben: die Steckbriefe bauen auf diesem Modul auf.
        from opencivil.projekt.aufbau import BAUTEILE
        if art not in {a.name for a in BAUTEILE}:
            raise KeyError(f"Eine Bauteilart «{art}» gibt es nicht.")
        return {k: t.objekt for k, t in self.teile.items() if t.art.name == art}

    @property
    def querschnitte(self) -> Dict[str, Plattenquerschnitt]:
        """Die Plattenquerschnitte, nach Kennung."""
        return self.objekte("platte")

    @property
    def querschnittsanalysen(self) -> Dict[str, Any]:
        """Die gezeichneten Querschnitte, nach Kennung."""
        return self.objekte("querschnittsanalyse")

    @property
    def balkensysteme(self) -> Dict[str, Balkensystem]:
        """Die Balkensysteme, nach Kennung -- Bauteile ohne Nachweise, mit ihrem Ergebnis."""
        return self.objekte("balkensystem")

    @property
    def balkensysteme3d(self) -> Dict[str, Balkensystem3d]:
        """Die 3D-Balkensysteme, nach Kennung -- wie die ebenen."""
        return self.objekte("balkensystem3d")

    @property
    def decken(self) -> Dict[str, Deckensystem]:
        """Die Decken, nach Kennung -- Bauteile ohne Nachweise, mit ihrem Ergebnis."""
        return self.objekte("decke")

    @property
    def fachwerkmodelle(self) -> Dict[str, Fachwerksystem]:
        """Die Fachwerkmodelle, nach Kennung -- Bauteile ohne Nachweise, mit ihrem Befund."""
        return self.objekte("fachwerkmodell")

    @property
    def mauerwerke(self) -> Dict[str, Mauerwerkswand]:
        """Die Wände aus Mauerwerk, nach Kennung."""
        return self.objekte("mauerwerk")

    @property
    def grundbrueche(self) -> Dict[str, Fundament]:
        """Die Fundamente der Grundbruchnachweise, nach Kennung."""
        return self.objekte("grundbruch")

    @property
    def setzungen(self) -> Dict[str, Setzungsfundament]:
        """Die Fundamente der Setzungsberechnungen, nach Kennung."""
        return self.objekte("setzung")

    @property
    def pfaehle(self) -> Dict[str, Pfahl]:
        """Die Pfähle, nach Kennung."""
        return self.objekte("pfahl")

    @property
    def boeschungen(self) -> Dict[str, Boeschungsobjekt]:
        """Die Böschungen, nach Kennung."""
        return self.objekte("boeschung")

    def feld(self, feld: str) -> Dict[str, Nachweis]:
        """
        Die Nachweise eines Feldes, nach ihrem Schluessel -- eine Sicht auf
        die Bauteile, in ihrer Folge. Bis 2026-10-25 stand jedes Feld als
        eigenes Woerterbuch im Aufbau, neben den Nachweisen der Bauteile. Ein
        Feld, das keine Art fuehrt (:attr:`Bauteilart.felder`), meldet sie,
        statt still ein leeres Verzeichnis zu geben.
        """
        # Hier und nicht oben: die Steckbriefe bauen auf diesem Modul auf.
        from opencivil.projekt.aufbau import BAUTEILE
        if not any(feld in art.felder for art in BAUTEILE):
            raise ValueError(f"Ein Nachweisfeld '{feld}' führt keine Bauteilart.")
        return {s: n for teil in self.teile.values() for f, s, n in teil.nachweise if f == feld}

    def alle_nachweisziele(self) -> List[str]:
        """Jeden Nachweis als Ziel -- auch einen ohne Lastfall, der nur fuer sein Bild rechnet."""
        return [n.id for teil in self.bauteile() for _, _, n in teil.nachweise]

    def eintragen(self, teil: "Bauteil", feld: str, schluessel: str,
                  nachweis: Nachweis) -> None:
        """
        Einen Nachweis anmelden: im Rechenwerk und bei seinem Bauteil, mit
        Feld und Schluessel -- ausser er ist ganz still, und es wird schnell
        gerechnet.

        Den schnellen Weg nimmt nur die Bewehrungssuche, und die zaehlt
        stille Urteile nicht (:func:`bewehrungssuche.bewerte`). Ein ganz
        stiller Nachweis kann ihr Ergebnis also nicht aendern, er kostet
        nur Zeit -- und bei der Stahlspannung, die immer mitlaeuft, ist
        das der groessere Teil der ganzen Rechnung. Exakt und nicht
        genaehert: gezaehlt wird dasselbe wie vorher.

        Jeder Nachweis geht hier durch, auch die, die nie still sind -- ein
        Weg zum Anmelden, nicht zwei. Darum haelt sich hier die Folge von
        :attr:`Bauteil.nachweise`.
        """
        felder = teil.art.felder
        if feld not in felder:
            raise ValueError(
                f"Ein Nachweisfeld '{feld}' führt die Bauteilart '{teil.art.name}' nicht – "
                f"ihre Felder (Bauteilart.felder) ordnen Herleitung und Bericht.")
        if self.schnell and nachweis.still:
            return
        nachweis.sammlung = teil.sammlung
        self.werk.registriere(nachweis)
        teil.nachweise.append((feld, schluessel, nachweis))
        # Python sortiert stabil: im selben Feld bleibt die Folge der Anmeldung.
        teil.nachweise.sort(key=lambda e: felder.index(e[0]))

    def kennzahlen_eintragen(self, teil: "Bauteil", prozedur: Kennzahlprozedur) -> None:
        """
        Kennzahlen anmelden: im Rechenwerk, als Ziel ihres Bauteils und unter
        ihm in der Zusammenfassung -- ein Weg wie fuer die Nachweise
        (:meth:`eintragen`). Bis 2026-11-27 schrieben Querschnittsanalyse und
        Pfahl dieselben drei Zeilen je selbst.
        """
        self.werk.registriere(prozedur)
        teil.weitere_ziele.append(prozedur.id)
        teil.kennzahlen += prozedur.kennzahlen

    def bauteile(self) -> List["Bauteil"]:
        """
        Jedes Bauteil, in der Reihenfolge von :data:`~opencivil.projekt.aufbau.BAUTEILE` und der
        Beschreibung: erst die Platten, dann die Querschnittsanalysen, dann
        die Balkensysteme -- sie lesen Werte der beiden anderen.

        Die eine Stelle, die diese Reihenfolge festlegt -- fuer die Rechenziele,
        den Zwischenspeicher und die Zusammenfassung.
        """
        return list(self.teile.values())

    def bauteil(self, kennung: str) -> "Bauteil":
        """Ein gebautes Bauteil -- fuer eines, dem noch etwas fehlt, sagt der Fehler, was."""
        teil = self.teile.get(kennung)
        if teil is not None:
            return teil
        unfertig = self.unfertige.get(kennung)
        if unfertig is not None:
            raise ProjektFehler(T("{grund}.", grund=unfertig.grund), wo=unfertig.wo,
                                falsch=unfertig.falsch)
        raise ProjektFehler(T("Ein Bauteil '{kennung}' gibt es im Aufbau nicht.", kennung=kennung))

    def bauteil_von(self, nachweis: Nachweis) -> "Bauteil":
        """Das Bauteil, bei dem ein Nachweis angemeldet ist."""
        for teil in self.teile.values():
            if any(n is nachweis for _, _, n in teil.nachweise):
                return teil
        raise ProjektFehler(T("Der Nachweis '{nachweis.id}' gehoert zu keinem Bauteil.",
                              nachweis=nachweis))

    def ziele_von(self, kennung: str) -> List[str]:
        """Die Rechenziele eines einzelnen Bauteils -- siehe :meth:`Bauteil.ziele`."""
        return self.bauteil(kennung).ziele()

    def ziele_je_bauteil(self) -> List[Tuple[str, List[str]]]:
        """
        Die Rechenziele Bauteil fuer Bauteil, in der Reihenfolge von
        :meth:`bauteile`.

        Die Oberflaeche geht darueber, um je Bauteil zwischenzuspeichern
        (:meth:`opencivil.web.speicher.Lauf.alles`); :meth:`berichtsziele`
        haengt sie aneinander. Vorher bildete jede der beiden die Folge
        selbst, und dass sie gleich war, stand nur im Docstring.
        """
        return [(b.kennung, self.ziele_von(b.kennung)) for b in self.bauteile()]

    def alle_ziele(self) -> List[str]:
        """
        Was ein vollstaendiger Lauf rechnet, in der Reihenfolge der Herleitung:
        erst die Baustoffe, dann Bauteil fuer Bauteil (:meth:`berichtsziele`).
        Wer ohne Oberflaeche rechnet, bekommt so denselben Bericht.
        """
        return self.materialziele() + self.berichtsziele()

    def berichtsziele(self) -> List[str]:
        """
        Was im Bericht steht: was die Bauteile rechnen, Bauteil fuer Bauteil
        wie im Baum und in der Herleitung der Seite (:meth:`ziele_je_bauteil`)
        -- ohne die Baustoffkennwerte, die niemand braucht. Die gebrauchten
        stellt der Bericht vor das erste Bauteil (:meth:`geordnete_baustoffe`,
        :func:`~opencivil.bericht.gliederung.bericht`).

        Bis 2026-12-10 ging er Feld fuer Feld durch die Nachweise aller
        Bauteile. Das Mauerwerk stand in der Herleitung darum nach dem
        Erdbeben und jedes Balkensystem am Ende, anders als im Baum und auf
        der Seite.
        """
        return [ziel for _, eigene in self.ziele_je_bauteil() for ziel in eigene]

    def urteile_von(self, kennung: str, urteile: Iterable[NachweisUrteil],
                    ) -> List[NachweisUrteil]:
        """
        Die Urteile eines Bauteils -- erkannt an den Nachweisen, die bei ihm
        angemeldet sind, und an denen, die es mit zeigt (:attr:`Bauteil.mitgezeigt`).

        Nicht am Namen: den Anzeigetext zu zerlegen hat schon einmal die
        Nachweise mehrerer Platten in dieselbe Tabelle gepackt.
        """
        teil = self.bauteil(kennung)
        eigene = {n.id for _, _, n in teil.nachweise}
        if not teil.mitgezeigt:
            return [u for u in urteile if u.raum in eigene]
        # Erst die eigenen, dann die mitgezeigten: das Kippen des Fundaments
        # steht im gebundenen Grundbruch nach Grundbruch und Gleiten.
        alle = list(urteile)
        gezeigt = {n.id for n in teil.mitgezeigt}
        return [u for u in alle if u.raum in eigene] + [u for u in alle if u.raum in gezeigt]

    def materialziele(self) -> List[str]:
        """
        Saemtliche Kennwerte aller Materialien -- in der Folge der Arten,
        Beton zuerst, dann die Staehle (:data:`~opencivil.material.arten.MATERIALARTEN`).

        Gehoert zum Regellauf: ein Material, das noch keine Platte verwendet,
        waere sonst nie Ziel und bliebe ungerechnet -- im Editor staenden dann
        leere Felder, obwohl die Sorte alles hergibt.

        Die Reihenfolge bestimmt zugleich den Aufbau der Herleitung: der Loeser
        arbeitet die Ziele der Reihe nach ab, und das Protokoll folgt ihm. So
        stehen erst die Baustoffe da und dann die Bauteile; der Bericht, der
        ohne die ungebrauchten rechnet (:meth:`berichtsziele`), stellt sie
        selbst nach vorn.
        """
        return [d.id for s in self.geordnete_baustoffe() for d in s.definitionen.values()]

    def geordnete_baustoffe(self) -> List[Baustoff]:
        """
        Die Baustoffe in der Folge der Arten, Beton zuerst, dann die Staehle
        (:data:`~opencivil.material.arten.MATERIALARTEN`), je Art wie in der
        Beschreibung -- so stehen sie in Herleitung und Bericht.
        """
        folge = list(MATERIALARTEN)
        return sorted(self.baustoffe.values(), key=lambda s: folge.index(s.art.value))


@dataclass(frozen=True)
class Unfertiges:
    """
    Ein Bauteil oder Material, dem noch etwas fehlt -- seine Liste im
    Projekt, sein Name, wie es in Meldungen heisst, und was
    (:meth:`Aufbau.unfertig`). ``falsch``: es fehlt nicht nur etwas, es
    widerspricht sich (:class:`~opencivil.projekt.meldung.ProjektFehler`).
    """

    liste: str
    name: str
    wo: str
    grund: str
    falsch: bool = False
    eintrag: Any = None
    """Der Eintrag selbst -- was er zeigt, auch ohne zu rechnen, liest die Zeichnung aus ihm."""

    form: Any = None
    """Was schon gebaut war (:attr:`~opencivil.projekt.meldung.ProjektFehler.form`)."""

    @property
    def meldung(self) -> str:
        """Für wen nach ihm fragt: «Platte 'Decke': noch keine Bewehrung.»"""
        return T("{wo}: {grund}.", wo=self.wo, grund=self.grund)


@dataclass
class Bauteil:
    """
    Ein gebautes Bauteil und was zu ihm gehoert. Wem ein Nachweis gehoert,
    steht hier -- niemand muss es aus einer Kennung wie «q1.x» zurueckgewinnen.
    """

    eintrag: Any
    """
    Der Eintrag des Projekts, aus dem es gebaut ist -- fuer ein Bild, das
    nach einem seiner Felder fragt, etwa der Normalkraft der M-V-Kurve.
    """
    art: "Bauteilart"
    objekt: Any
    """Der Plattenquerschnitt, die Querschnittsanalyse oder das Balkensystem."""

    vorab: List[str] = field(default_factory=list)
    """
    Was es vor seinen Nachweisen herleitet: bei einer Analyse die Stellen
    eines Balkensystems, die ihre Lastfaelle sind (:attr:`aus_system`).
    """

    nachweise: List[Tuple[str, str, Nachweis]] = field(default_factory=list)
    """
    Feld, Schluessel und Nachweis, angemeldet ueber :meth:`Aufbau.eintragen`:
    in der Folge der Felder seiner Art (:attr:`Bauteilart.felder`), der seiner
    Herleitung, und im selben Feld in der Folge der Anmeldung.
    """

    weitere_ziele: List[str] = field(default_factory=list)
    """Was es ausser seinen Nachweisen rechnet -- ein Balkensystem seine Querschnitte und sich."""

    kennzahlen: List[Kennzahl] = field(default_factory=list)
    """
    Was es beschreibt, gleich welche Lastfaelle es gibt, in der Folge der
    Zusammenfassung -- jede so, wie ihr Erzeuger sie nennt.
    """

    ohne_nachweis: str = ""
    """Warum es keinen seiner Nachweise fuehrt -- leer, wenn nichts fehlt (:meth:`Aufbau.ohne_nachweis`)."""

    hinweise: List[str] = field(default_factory=list)
    """
    Was die Zusammenfassung unter seinen Nachweisen als Hinweis zeigt, ohne
    dass ein Nachweis es sagt -- beim Fundament, wo die Bewehrung eine Regel
    nicht einhaelt oder es nicht starr ist
    (:mod:`opencivil.fundament.ausbildung`).
    """

    schubfluss: Any = None
    """
    Bei einer Querschnittsanalyse mit Schnitt und Fall ihr Schubfluss
    (:class:`~opencivil.nachweis.qa_schubfluss.SchubflussQA`): seine Zeilen
    stehen unter dem Bauteil wie die Kennzahlen. Sonst keiner.
    """

    aus_system: Any = None
    """
    Bei einer Querschnittsanalyse mit Balkensystem, was sie daraus nahm
    (:class:`~opencivil.projekt.aufbau.aus_system.AusDemSystem`), ebenso bei
    einer Verbindung (:class:`~opencivil.projekt.aufbau.von_stabenden.VonStabenden`).
    Sonst nichts.
    """

    sammlung: Optional[Sammlung] = None
    """
    Welche seiner Faelle jeder Nachweis nur mit dem massgebenden zeigt: bei
    einer Analyse oder Verbindung die Stellen ihres Balkensystems. ``None``: jeden.
    """

    mitgezeigt: List[Nachweis] = field(default_factory=list)
    """
    Nachweise anderer Bauteile, die seine Tabelle nach den eigenen zeigt,
    je mit dem Auge zu ihrer Herleitung (:meth:`Aufbau.urteile_von`): beim
    Fundament Grundbruch, Gleiten und Setzung seiner gebundenen Eintraege,
    beim gebundenen Grundbruch das Kippen des Fundaments
    (:mod:`~opencivil.projekt.aufbau.fundament`). Gerechnet werden sie dort,
    wo sie angemeldet sind.
    """

    @property
    def kennung(self) -> str:
        return self.eintrag.kennung

    @property
    def name(self) -> str:
        return self.eintrag.name

    @property
    def raum(self) -> str:
        """Der Namensraum seiner Werte und Urteile."""
        return self.objekt.id

    def im_feld(self, feld: str) -> List[Nachweis]:
        """Seine Nachweise in einem Feld des :class:`Aufbau`, in der Folge der Anmeldung."""
        return [n for f, _, n in self.nachweise if f == feld]

    def ziele(self) -> List[str]:
        """
        Was ein Lauf fuer dieses Bauteil rechnet: was es vorab herleitet, seine
        Nachweise (:attr:`nachweise`), dann die weiteren Ziele.
        """
        return self.vorab + [n.id for _, _, n in self.nachweise] + self.weitere_ziele


@dataclass
class Gebunden:
    """
    Ein Eintrag, den ein anderes Bauteil bindet: der Grundbruch und die
    Setzungen eines Fundaments (:mod:`~opencivil.projekt.aufbau.fundament`).
    Er steht in keiner Liste des Projekts und wird nicht gespeichert; jeder
    Aufbau baut ihn neu aus seinem Besitzer, mit dem Code seiner App.
    """

    eintrag: Any
    """Der Eintrag, wie seine App ihn kennt -- ein Grundbruch, eine Setzung."""

    liste: str
    """Die Liste seiner App: «grundbrueche»."""

    besitzer: Any
    """Der Eintrag, der ihn bindet."""

    besitzerliste: str
    """Dessen Liste: «einzelfundamente»."""


# ===========================================================================
# Was mehr als eine Bauteilart braucht
# ===========================================================================


def baustoff_bauen(eintrag: MaterialEintrag, symbol_index: str, wo: str) -> Baustoff:
    """
    Das Material als Baustoff, mit seinen Abweichungen -- erst nach seinen
    Regeln (:func:`~opencivil.projekt.lesen.inhalt_pruefen`): ein Kennwert,
    den es nicht gibt, oder eine Zahl ausserhalb seines Bereichs haelt hier an.
    """
    inhalt_pruefen(eintrag, wo)
    bauer = MATERIALARTEN[eintrag.art].bauen
    roh = bauer(eintrag.sorte, praefix=f"{eintrag.art}.{eintrag.kennung}")
    abweichungen = {
        kurzname: Groesse(zahl, roh.definition(kurzname).einheit)
        for kurzname, zahl in eintrag.abweichungen.items()
    }
    return bauer(
        eintrag.sorte,
        name=eintrag.anzeigename,
        praefix=f"{eintrag.art}.{eintrag.kennung}",
        abweichungen=abweichungen,
        symbol_index=symbol_index,
    )


def material(baustoffe: Mapping[str, Baustoff], kennung: str, art: Union[str, Sequence[str]],
             wo: str, feld: str) -> Baustoff:
    """
    Das Material, das ``feld`` des Bauteils ``wo`` waehlt: es muss es geben,
    und es muss von dieser Art sein -- oder von einer dieser Arten, etwa bei
    der Flaeche einer Querschnittsanalyse
    (:func:`~opencivil.projekt.materialfelder.materialfeld`). Fuer ein Feld
    eines Eintrags nimmt man :func:`material_von`.
    Ohne Angabe gilt nicht «das erste im
    Projekt» -- bis 2026-10-16 bekamen Buegel und Staebe ohne Stahl still den
    ersten. ``feld`` heisst wie in der Oberflaeche: was nicht stimmt, steht
    am Bauteil (:meth:`Aufbau.unfertig`), dort genuegt das Feld.
    """
    gefunden = baustoffe.get(kennung)
    grund = materialgrund(kennung, None if gefunden is None
                          else (gefunden.art.value, gefunden.name), art)
    if grund:
        raise ProjektFehler(T("{wo}: {grund}.", wo=feld, grund=grund.text), wo=wo, falsch=grund.falsch)
    return gefunden


def material_von(baustoffe: Mapping[str, Baustoff], eintrag: Any, feld: str, wo: str,
                 heisst: str) -> Optional[Baustoff]:
    """
    Das Material im Feld ``feld`` des Bauteils ``eintrag``, nach den Arten,
    die das Feld nimmt (:func:`material`) -- ``None``, wo es nicht wirkt:
    der Beton eines Mikropfahls, das Wasser eines undrainierten Bodens
    (:func:`~opencivil.projekt.materialfelder.wirkt`). ``heisst`` nennt das
    Feld wie die Maske. Bis 2026-12-11 nannte jeder Aufruf die Art selbst,
    und wann es wirkt, fragte er davor.
    """
    if not wirkt(eintrag, feld):
        return None
    return material(baustoffe, getattr(eintrag, feld), stoffe_des_felds(type(eintrag), feld),
                    wo, heisst)


def kennwert(aufbau: Aufbau, stoff: Baustoff, kurzname: str) -> Groesse:
    """
    Ein Kennwert eines Materials, wie das Projekt ihn rechnet: mit
    Abweichungen und Ueberschreibungen. Fuer eine Regel, die ein Bauteil
    schon beim Bauen gegen ein Material prueft -- den Boden gegen das Gewicht
    seines Wassers. Dafuer stehen die Materialien vor den Bauteilen im Werk
    (:func:`~opencivil.projekt.aufbau.aufbauen`).
    """
    ziel = stoff.id_von(kurzname)
    return aufbau.werk.loese(ziel, ohne_herleitung=True).werte[ziel].groesse


def schwerer_als_wasser(boden: Baustoff, wasser: Baustoff, aufbau: Aufbau, wo: str) -> None:
    """
    Haelt auf, wenn der Boden ``boden`` gesaettigt nicht schwerer ist als
    sein Wasser: unter dem Spiegel zaehlt gamma_g - gamma_w, und ohne Gewicht
    gibt es dort weder Reibung noch Widerstand. Fuer Grundbruch und Pfahl --
    bis 2026-11-27 je in den Regeln ihres Eintrags, als gamma_w noch eine
    Zahl dort war, bis 2026-12-18 mit der einen Raumlast, die ein Eintrag
    damals hatte.
    """
    gamma_g = kennwert(aufbau, boden, "gamma_g").in_einheit(KN_PRO_M3)
    gamma_w = kennwert(aufbau, wasser, "gamma_fl").in_einheit(KN_PRO_M3)
    if gamma_g <= gamma_w:
        raise ProjektFehler(T("der Boden «{boden}» ist gesättigt mit γ_g = {gamma_g:g} kN/m³ nicht "
                              "schwerer als das Wasser «{wasser}» mit γ_w = {gamma_w:g} kN/m³ – "
                              "unter dem Grundwasser trüge er nichts.", boden=boden.name,
                              gamma_g=gamma_g, wasser=wasser.name, gamma_w=gamma_w),
                            wo=wo, falsch=True)


def tragender_boden(aufbau: Aufbau, boden: Baustoff, verhalten: Verhalten, wo: str) -> None:
    """
    Haelt auf, wenn der Boden ``boden`` mit ``verhalten`` nichts traegt --
    undrainiert ohne s_u,k, drainiert ohne Reibung
    (:func:`~opencivil.geotechnik.verhalten.fehlende_festigkeit`): rot, denn
    zu aendern ist, was dasteht, der Boden oder das Verhalten. Fuer
    Grundbruch und Pfahl -- bis 2026-12-18 in den Regeln ihres Eintrags, als
    die Zahlen noch dort standen. Mit den Zahlen, die das Projekt rechnet,
    samt Ueberschreibungen (:func:`kennwert`).
    """
    zahl = {k: kennwert(aufbau, boden, k).in_einheit(einheit)
            for k, einheit in (("phi_k", GRAD), ("c_k", KPA), ("s_u", KPA))}
    satz = fehlende_festigkeit(Festigkeit(verhalten, **zahl), boden.name)
    if satz is not None:
        raise ProjektFehler(T("{satz}.", satz=satz), wo=wo, falsch=True)


def ohne_kombination(kombinationen: Sequence[Any]) -> str:
    """Warum ein Bauteil mit Einwirkungen keinen Nachweis fuehrt: es hat noch keine, oder jede ist aus."""
    return (T("jede Kombination ist ausgeschaltet") if kombinationen
            else T("noch keine Kombination – unter «Einwirkungen» eine anlegen"))


class Grund(NamedTuple):
    """
    Warum eine Wahl nicht rechnet, klein beginnend. ``falsch``: sie
    widerspricht sich -- etwa ein Stahl, wo ein Beton hingehoert -- und steht
    rot. Sonst fehlt nur etwas, und sie steht grau, auch wo die Rechnung ohne
    sie anhaelt (Benutzer, 2026-11-19).
    """

    text: str
    falsch: bool = False


def materialgrund(kennung: str, gefunden: Optional[Tuple[str, str]],
                  art: Union[str, Sequence[str]]) -> Optional[Grund]:
    """
    Was an der Wahl eines Materials nicht stimmt, ohne Ort -- ``None``, wenn
    sie stimmt. ``gefunden`` sind Art und Name des gewaehlten, ``None``, wenn
    es das nicht gibt; ``art`` eine Art oder mehrere, die passen. Falsch ist
    nur die falsche Art -- «ist kein Beton, Baustahl oder Holz», «ist keine
    Fluessigkeit» (:func:`~opencivil.material.arten.keines`); ein geloeschtes oder
    noch nicht gewaehltes fehlt nur. Das geloeschte nennt der Satz nicht beim
    Namen: den kennt das Projekt nicht mehr, und die Kennung steht nirgends,
    wo der Benutzer sie saehe -- bis 2026-11-19 hiess es «das Material 'b9'».
    Die Regel fuer :func:`material` und fuer die Meldungen an der Zeichnung
    (:func:`opencivil.web.zeichengeometrie.geometrie`).
    """
    if gefunden is None:
        return Grund(T("das gewählte Material gibt es nicht mehr – eines wählen") if kennung
                     else T("noch kein Material gewählt"))
    arten = (art,) if isinstance(art, str) else tuple(art)
    if gefunden[0] not in arten:
        return Grund(T("«{name}» ist {keines}", name=gefunden[1], keines=keines(arten)),
                     falsch=True)
    return None


def ueberschreibungen_setzen(projekt: "Projekt", werk: Rechenwerk,
                              aufbau: Aufbau) -> None:
    """
    Die von Hand ueberschriebenen Kennwerte -- dass es sie gibt, prueft
    ``baustoff_bauen``. Ein Material, das nicht rechnet, hat keine.
    """
    for eintrag in projekt.materialien:
        baustoff = aufbau.baustoffe.get(eintrag.kennung)
        if baustoff is not None:
            _ueberschreiben(werk, eintrag, baustoff)


def _ueberschreiben(werk: Rechenwerk, eintrag: MaterialEintrag, baustoff: Baustoff) -> None:
    for kurzname, zahl in eintrag.ueberschreibungen.items():
        definition = baustoff.definition(kurzname)
        werk.setze(definition.id, Groesse(zahl, definition.einheit))


def baustoff_im_werk(eintrag: MaterialEintrag, werk: Rechenwerk) -> Optional[Baustoff]:
    """
    Ein Material als Baustoff in ``werk``, mit Abweichungen und
    Ueberschreibungen, wie das Projekt es rechnet -- ohne das Projekt zu
    bauen. ``None``, wenn es nicht rechnet: was ihm fehlt, sagt es selbst.
    Fuer das Zeichenfenster, das zu einem Spannglied schon beim Zeichnen
    seine Spannkraft nennt (:mod:`opencivil.web.zeichengeometrie`).
    """
    try:
        baustoff = baustoff_bauen(eintrag, "", ort_von(eintrag))
    except ProjektFehler:
        return None
    baustoff.ins_rechenwerk(werk)
    _ueberschreiben(werk, eintrag, baustoff)
    return baustoff


def stoffe_von(aufbau: Aufbau, baustoffe: Iterable[Baustoff]) -> Dict[str, Baustoff]:
    """
    Die Baustoffe eines Bauteils unter ihrer Kennung im Projekt -- danach
    waehlt ein Kapitel seine Werte je Material
    (:class:`~opencivil.projekt.eintraege.JeMaterial`).
    """
    ids = {b.id for b in baustoffe}
    return {kennung: b for kennung, b in aufbau.baustoffe.items() if b.id in ids}


def spannungsfaelle(eintrag, stoffe: Mapping[str, Baustoff], aufbau: Aufbau) -> None:
    """Die eingeschalteten Spannung-Dehnung-Analysen eines Bauteils, jede mit ihrer Wahl an ihm."""
    aktive = [(s, s.wahl(stoffe)) for s in eintrag.spannungsfaelle if s.aktiv]
    if aktive:
        aufbau.spannungsfaelle[eintrag.kennung] = aktive


class Spannungsart(NamedTuple):
    """Einer der beiden Nachweise der Stahlspannung: wo er steht, was er rechnet, wogegen."""

    feld: str
    """Sein Feld im Aufbau, beim gezeichneten Querschnitt mit «qa_» davor."""

    liste: str
    """Das Feld des Bauteils mit seinen Faellen (:class:`~opencivil.projekt.eintraege.Gebrauchsliste`)."""

    art: Grenzzustand
    """Unter welchen Kombinationen er gilt."""

    grenze: Type[Spannungsgrenze]


#: Die beiden, in der Folge der Herleitung.
SPANNUNGEN: Tuple[Spannungsart, ...] = (
    Spannungsart("spannung_riss", "quasistaendig", Grenzzustand.QUASISTAENDIG, GrenzeAusRissbreite),
    Spannungsart("spannung", "haeufig", Grenzzustand.HAEUFIG, GrenzeGegenFliessen),
)


def spannungsnachweise(eintrag, ort: Stahlspannungsort,
                        kombinationen: Callable[[Grenzzustand], Sequence[Any]],
                        fall: Callable[[str, Any, float], Any], *, praefix: str, kennung: str,
                        aufbau: Aufbau, teil: Bauteil) -> None:
    """
    Die Stahlspannung, zweimal: aus der Rissbreite unter quasi-staendiger
    Einwirkung (bei jeder Anforderung) und gegen Fliessen unter haeufiger
    (nur bei erhoehter und hoher). Welche wann gilt, weiss die Grenze selbst.

    Fuer die Platte und den gezeichneten Querschnitt dieselbe Schleife: ``ort``
    sagt, wo gemessen wird, ``kombinationen`` zur Art, woraus sie ihre Faelle
    ableitet, ``fall`` macht die Faelle
    (:func:`_gebrauchsfaelle`), ``praefix`` das Feld des Aufbaus -- «qa_»
    beim gezeichneten Querschnitt. Bis 2026-10-17 stand sie zweimal da.
    """
    for feld, name, art, grenze in SPANNUNGEN:
        liste = getattr(eintrag, name)
        if not grenze.gilt_bei(eintrag.rissanforderung):
            continue
        faelle, laute, anteil = _gebrauchsfaelle(kombinationen(art), liste, fall)
        if not faelle:
            continue
        spannung = Spannungsbegrenzung(ort, faelle, grenze=grenze,
                                       anforderung=eintrag.rissanforderung,
                                       wahl=liste.wahl.wahl(stoffe_von(aufbau, ort.baustoffe)),
                                       anteil=anteil)
        spannung.stillstellen([f.name for f in faelle], laute)
        aufbau.eintragen(teil, f"{praefix}{feld}", kennung, spannung)


def _gebrauchsfaelle(
    kombinationen: Sequence[Any], liste: Gebrauchsliste,
    fall: Callable[[str, Any, float], Any],
) -> Tuple[List[Any], List[str], Optional[float]]:
    """
    Die Lastfaelle eines Stahlspannungsnachweises -- welche laut sind, und
    mit welchem Anteil abgeleitete laut mitrechnen (sonst ``None``): den
    nennt die Herleitung als Annahme.

    Einmal fuer die haeufigen, einmal fuer die quasi-staendigen; beide
    Listen werden gleich gebildet und unterscheiden sich nur im Anteil.
    ``fall(name, eintrag, faktor)`` macht aus einem Eintrag -- einer
    Kombination der Tragsicherheit oder einem eigenen Fall -- den Fall des
    Nachweises: bei der Platte einen
    :class:`~opencivil.nachweis.spannungsbegrenzung.Gebrauchsfall`, beim
    gezeichneten Querschnitt einen :class:`~opencivil.querschnitt.analyse.Lastfall`.

    Die eigens angegebenen, und zusaetzlich die Tragsicherheitsfaelle mit
    ``liste.anteil`` Prozent. Beides nebeneinander: der Anteil ist eine bequeme
    Abschaetzung, deckt aber nicht den Fall ab, den es nur unter
    Gebrauchslast gibt. Wer einen solchen kennt, soll ihn dazustellen
    koennen, ohne die Abschaetzung fuer alle anderen aufzugeben.

    Die abgeleiteten Faelle entstehen auch dann, wenn
    ``liste.aus_tragsicherheit`` aus ist
    -- dann eben still. Sie ganz wegzulassen hiesse, den Nachweis erst auf
    Verlangen zu fuehren; so steht wenigstens ein Hinweis da, wenn die
    Abschaetzung nicht aufgeht.

    **Was das kostet.** Jeder Fall ist ein Gleichgewicht am gerissenen
    Querschnitt, also ein Durchlauf des Faserloesers -- rund 8 ms.
    Gemessen an der Beispielplatte mit drei Kombinationen: der
    quasi-staendige Nachweis laeuft immer und hebt die ganze Rechnung von
    27 auf 52 ms; bei erhoehter Anforderung kommt der haeufige dazu, 79 ms.
    Die Bewehrungssuche zahlt davon nichts, solange beide still sind --
    im schnellen Aufbau entstehen ganz stille Nachweise gar nicht (2.5
    statt 29 ms je Bewertung bei erhoehter Anforderung). Wer die Zeit
    auch in der Anzeige zurueckhaben will, kommt nicht an dieser Stelle
    weiter, sondern am Loeser.

    Die Rechnung steht hier und nicht in der Oberflaeche: dort waere sie
    eine zweite Wahrheit.
    """
    abgeleitet = [fall(abgeleiteter_fallname(k.name, liste.anteil), k, liste.anteil / 100.0)
                  for k in kombinationen if k.aktiv]
    eigen = [fall(h.name, h, 1.0) for h in liste.faelle if h.aktiv]
    laute = [f.name for f in eigen]
    if liste.aus_tragsicherheit:
        laute += [f.name for f in abgeleitet]
    anteil = liste.anteil if liste.aus_tragsicherheit and abgeleitet else None
    return abgeleitet + eigen, laute, anteil


def knickfall(k: KnickEintrag, klasse: type = Knickfall, **mehr: Any) -> Knickfall:
    """
    Ein Knickfall aus seiner Beschreibung -- jede Zahl in der Einheit ihres
    Feldes; ``mehr`` fuer die Analyse.
    """
    return klasse(name=k.name, **{f: als_groesse(k, f) for f in (
        "N_Ed", "M_Ed_1", "laenge", "knicklaenge")}, **mehr)
