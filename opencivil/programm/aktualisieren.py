"""
opencivil/programm/aktualisieren.py -- neue Fassungen des Programms holen.

VERANTWORTUNG:
Was die Einstellungen unter «Updates» zeigen und tun
(``web/js/aktualisierung.js``): fragen, ob es auf GitHub eine neuere
Fassung gibt (:mod:`~opencivil.programm.freigaben`), sie holen und ins
Paket legen (:meth:`Aktualisierung.holen`), und waehlen, welche Fassung
beim naechsten Start laeuft (:meth:`Aktualisierung.waehlen`). Nur aus dem
Paket (:func:`~opencivil.programm.paketordner.paket`): aus dem Quellcode
kommt Neues mit «git pull».

WIE OFT:
Der Schalter «Updates» hat drei Stellungen (:class:`Modus`): «automatisch»
holt eine neue Fassung von selbst, «melden» sagt sie einmal an, «aus»
fragt GitHub nie. Gefragt wird, wenn die Seite startet, hoechstens einmal
am Tag -- nicht beim allerersten Start, an dem sie erst fragt, wie es sein
soll --, und wann immer jemand «Jetzt pruefen» klickt.

EINE FASSUNG HOLEN:
Erst die Pruefsummen der Freigabe, dann ihr Zip, mit einer Obergrenze.
Stimmt seine Pruefsumme, kommt es in einen Ordner neben den Fassungen, der
keine ist (``.neu-1.2``): nur Dateien, nur unter «OpenCivil/», nichts
hinaus (:func:`auspacken`). Nennt sein ``fassung.json`` die Fassung der
Marke und passt es zum Paket -- dasselbe Python, dasselbe Pyodide
(:func:`unpassend`) --, bekommt der Ordner den Namen der Fassung, und
``programm/aktuell`` nennt sie: sie gilt ab dem naechsten Start. Die vorige
bleibt bis zum naechsten Update; was aelter ist und nicht laeuft, geht weg
(:func:`~opencivil.programm.paketordner.weglegen`). Bricht etwas ab, laeuft
alles weiter wie zuvor; was halb daliegt, raeumt das naechste Holen weg.
Passt eine Fassung nicht zum Paket, merkt sich das Programm das: es laedt
sie nicht jeden Tag neu, und die Seite sagt, dass es das ganze Paket neu
braucht.

ZURUECK:
Jede Fassung, die im Paket liegt, laesst sich fuer den naechsten Start
waehlen. Von selbst holt das Programm danach nur, was neuer ist als die
neueste im Paket: wer zurueckgeht, bleibt dort, bis eine neuere kommt.

WAS ES SICH MERKT:
Die Stellung des Schalters steht in den Einstellungen des Programms
(:data:`~opencivil.programm.pfade.EINSTELLUNGEN`), was GitHub zuletzt
gesagt hat, wann, und welche Fassung schon angesagt ist, im Zustand
(:data:`ZUSTAND`). Ohne ihn fragte jeder Start von neuem. Gelesen wird er
einmal, geprueft, als :class:`Gemerkt`; was daraus folgt -- welche Fassungen
neuer sind, ob die neueste passt, welche sich holen laesst --, sagt die
:class:`Lage`, fuer die Seite und fuer das Holen im Hintergrund.
"""

from __future__ import annotations

import re
import shutil
import stat
import threading
import zipfile
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Dict, Optional, Tuple

from opencivil import fassung
from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import Wahl, stellungen
from opencivil.programm import merken, pfade
from opencivil.programm.freigaben import (
    DATENSCHUTZ, GITHUB, Freigabe, FreigabeFehler, Quelle, freigaben, laden, text,
)
from opencivil.programm.paketordner import (
    AKTUELL, BRAUCHT, HALB, LADEN, MITGEBRACHT, NEU, OBEN, PROGRAMM, SUMMEN, ZIP, aktuelle,
    fassungen, umbenennen, weglegen,
)
from opencivil.programm.sperre import sperren
from opencivil.projekt.datei import DateiFehler, schreiben


class Modus(Wahl):
    """Die Stellungen des Schalters «Updates» -- mit dem, was jede bewirkt."""

    AUTOMATISCH = "automatisch"
    MELDEN = "melden"
    AUS = "aus"

    @property
    def beschriftung(self) -> str:
        return {Modus.AUTOMATISCH: T("automatisch"), Modus.MELDEN: T("nur melden"),
                Modus.AUS: T("aus")}[self]

    @property
    def erklaerung(self) -> str:
        return {Modus.AUTOMATISCH: T("Fragt GitHub beim Start, höchstens einmal am Tag, und holt "
                                     "eine neue Fassung von selbst; sie läuft ab dem nächsten "
                                     "Start."),
                Modus.MELDEN: T("Fragt GitHub beim Start, höchstens einmal am Tag, und sagt eine "
                                "neue Fassung einmal an; geholt wird sie erst auf Klick."),
                Modus.AUS: T("Fragt GitHub nie von selbst, nur mit «Jetzt prüfen».")}[self]


#: Welche Stellung gilt, bis jemand waehlt.
VORGABE = Modus.MELDEN

#: Was sich das Programm ueber die Freigaben merkt, im Zustandsordner.
ZUSTAND = "aktualisierung.json"

#: Wer gerade eine Fassung holt, haelt diese Datei unter ``programm/`` gesperrt.
HOLT = ".holt"

#: So gross duerfen Zip und Pruefsummen hoechstens sein, so gross das Programm ausgepackt.
ZIP_BYTES = 200_000_000
SUMMEN_BYTES = 100_000
AUSGEPACKT_BYTES = 1_000_000_000

#: So viele Freigaben merkt sich das Programm, die neuesten.
GEMERKT = 10


class AktualisierungsFehler(Exception):
    """Eine Fassung laesst sich nicht holen oder waehlen -- mit dem Satz, der sagt, warum."""


def _jetzt() -> datetime:
    return datetime.now(timezone.utc)


@dataclass(frozen=True)
class Unpassend:
    """
    Dass das Holen Fassung ``fassung`` abwies, weil sie nicht zum Paket
    passt, das ``paket`` mitbrachte -- und warum.
    """

    fassung: str
    paket: Any
    grund: str


@dataclass(frozen=True)
class Gemerkt:
    """
    Was sich das Programm ueber die Freigaben merkt (:data:`ZUSTAND`), einmal
    gelesen und geprueft (:meth:`lesen`): wann es GitHub zuletzt gefragt hat
    und was dabei schiefging, die Freigaben, die neueste zuerst, welche nicht
    zum Paket passt, und welche Fassung die Seite schon angesagt hat. Bis
    2026-12-11 pruefte jede von sechs Stellen das rohe Objekt fuer sich.
    """

    geprueft: Optional[datetime] = None
    fehler: Optional[str] = None
    freigaben: Tuple[Freigabe, ...] = ()
    unpassend: Optional[Unpassend] = None
    angesagt: Optional[str] = None

    @classmethod
    def lesen(cls, pfad: Path) -> "Gemerkt":
        """Was in ``pfad`` steht; was nicht taugt, fehlt -- die Datei darf kaputt sein."""
        roh = merken.lesen(pfad)
        unpassend = roh.get("unpassend")
        if not (isinstance(unpassend, dict) and isinstance(unpassend.get("fassung"), str)
                and isinstance(unpassend.get("grund"), str)):
            unpassend = None
        return cls(geprueft=_zeit(roh.get("geprueft")), fehler=_text(roh.get("fehler")),
                   freigaben=_freigaben(roh.get("freigaben")),
                   unpassend=unpassend and Unpassend(unpassend["fassung"], unpassend.get("paket"),
                                                     unpassend["grund"]),
                   angesagt=_text(roh.get("angesagt")))


@dataclass(frozen=True)
class Lage:
    """
    Was das Programm in einem Augenblick ueber neue Fassungen weiss
    (:meth:`Aktualisierung.lage`): was es sich gemerkt hat, welche Freigaben
    neuer sind als die neueste Fassung im Paket, die neueste zuerst, warum die
    neueste nicht zum Paket passt, und welche Fassung eben kommt.
    """

    gemerkt: Gemerkt
    neuere: Tuple[Freigabe, ...]
    grund: Optional[str]
    laedt: Optional[str]

    @property
    def neueste(self) -> Optional[str]:
        return self.neuere[0].fassung if self.neuere else None

    @property
    def holbar(self) -> Optional[str]:
        """
        Die Fassung, die sich jetzt holen laesst: die neueste, wenn sie zum
        Paket passt und nicht eben kommt -- fuer den Knopf und fuer das Holen
        im Hintergrund. Bis 2026-12-11 las der Hintergrund sie aus dem, was
        die Seite bekommt.
        """
        return self.neueste if self.grund is None and self.laedt is None else None


class Aktualisierung:
    """
    Die Updates des Pakets in ``paket``: die Stellung des Schalters steht in
    ``einstellungen``, was GitHub gesagt hat, in ``zustand``. Die Orte nach
    XDG gibt :meth:`fuer`; ein Test nimmt leere Ordner, eine nachgebaute
    :class:`~opencivil.programm.freigaben.Quelle` und eine Uhr, die er
    stellt. ``laeuft`` ist die Fassung dieses Prozesses. Was die Seite tun
    kann, nennt :meth:`taten`, je Tat ein Weg
    (:mod:`~opencivil.programm.einstellungen`).
    """

    WEG = "aktualisierung"

    #: Was die Seite sieht, wo das Programm aus dem Quellcode laeuft.
    OHNE_PAKET = T("Das Programm läuft aus dem Quellcode und holt keine Fassungen: im Ordner des "
                   "Codes mit «git pull» aktualisieren.")

    #: Was eine Tat wirft, wenn sie nicht geht -- ihr Satz geht zur Seite.
    FEHLER = (AktualisierungsFehler, DateiFehler, FreigabeFehler)

    def __init__(self, paket: Path, einstellungen: Path, zustand: Path, *,
                 quelle: Quelle = GITHUB, laeuft: Optional[str] = None,
                 uhr: Callable[[], datetime] = _jetzt) -> None:
        self.paket, self.einstellungen, self.zustand = paket, einstellungen, zustand
        self.quelle, self.uhr = quelle, uhr
        self.laeuft = laeuft or fassung.FASSUNG
        #: Die Fassung, die eben im Hintergrund kommt (:meth:`_im_hintergrund`).
        self._laedt: Optional[str] = None
        self._schloss = threading.Lock()

    @classmethod
    def fuer(cls, paket: Path) -> "Aktualisierung":
        return cls(paket, einstellungen=pfade.einstellungen() / pfade.EINSTELLUNGEN,
                   zustand=pfade.zustand() / ZUSTAND)

    @property
    def programm(self) -> Path:
        return self.paket / PROGRAMM

    # -- Was die Seite sieht und tut ------------------------------------------

    def taten(self) -> Tuple[Callable[..., Optional[str]], ...]:
        """
        Den Schalter stellen, GitHub jetzt fragen oder beim Start, wenn es
        faellig ist, eine Fassung holen oder fuer den naechsten Start waehlen,
        und festhalten, dass die Seite eine angesagt hat.
        """
        return (self.modus, self.pruefen, self.beim_start, self.holen, self.waehlen,
                self.angesagt)

    def stand(self) -> Dict[str, Any]:
        """
        Fuer die Seite: der Schalter (``modus``) mit seinen Stellungen
        (``modi``) und was an GitHub geht (``datenschutz``), welche Fassung
        laeuft und welche beim naechsten Start (``laeuft``, ``startet``),
        welche im Paket liegen, mit ihrem Namen (``fassungen``), was die
        neueren bringen, von der neuesten an (``neu``), welche sich holen
        laesst (``holen``) und
        welche eben kommt (``laedt``), in Saetzen, wie es steht (``saetze``),
        ob es das ganze Paket neu braucht (``paket_neu``) und welche Fassung
        die Seite beim Start einmal ansagt (``ansagen``).
        """
        lage = self.lage()
        modus = self.stellung()
        startet = aktuelle(self.paket)
        neueste = lage.neueste
        ansagen = None
        if (neueste and modus is not Modus.AUS and lage.gemerkt.angesagt != neueste
                and (lage.grund or modus is Modus.MELDEN)):
            ansagen = neueste
        saetze = [T("Es läuft Fassung {laeuft}.", laeuft=self.laeuft)
                  if startet in (None, self.laeuft) else
                  T("Es läuft Fassung {laeuft}; beim nächsten Start Fassung {startet}.",
                    laeuft=self.laeuft, startet=startet)]
        saetze.append(self._github_satz(lage))
        return {
            "paket": str(self.paket),
            "modus": modus,
            "modi": stellungen(Modus),
            "datenschutz": DATENSCHUTZ,
            "laeuft": self.laeuft,
            "startet": startet,
            "fassungen": [{"fassung": name, "name": T("Fassung {name}", name=name)}
                          for name in fassungen(self.paket)],
            "neu": [{"fassung": f.fassung, "saetze": {s: list(t) for s, t in f.neu.items()}}
                    for f in lage.neuere],
            "holen": lage.holbar,
            "laedt": lage.laedt,
            "saetze": saetze,
            "paket_neu": lage.grund is not None,
            "freigaben": fassung.FREIGABEN,
            "ansagen": ansagen,
        }

    def lage(self) -> Lage:
        """Was das Programm jetzt ueber neue Fassungen weiss (:class:`Lage`)."""
        with self._schloss:
            gemerkt, laedt = Gemerkt.lesen(self.zustand), self._laedt
        vorhanden = fassungen(self.paket)
        grenze = fassung.zahlen(vorhanden[-1]) if vorhanden else (-1, -1, -1)
        neuere = tuple(f for f in gemerkt.freigaben if fassung.zahlen(f.fassung) > grenze)
        # Warum die neueste nicht passt -- wenn das Holen es so gesagt hat, mit diesem Paket.
        unpassend = gemerkt.unpassend
        grund = (unpassend.grund if unpassend is not None and neuere
                 and unpassend.fassung == neuere[0].fassung
                 and unpassend.paket == merken.lesen(self.paket / MITGEBRACHT) else None)
        return Lage(gemerkt, neuere, grund, laedt)

    def stellung(self) -> Modus:
        """Die Stellung des Schalters «Updates» -- was nicht taugt, gilt als :data:`VORGABE`."""
        gemerkt = merken.lesen(self.einstellungen).get("updates")
        return next((modus for modus in Modus if modus == gemerkt), VORGABE)

    # -- Fragen --------------------------------------------------------------

    def pruefen(self) -> None:
        """Fragt GitHub nach den Freigaben und merkt sich die Antwort -- oder, dass keine kam."""
        wann = self.uhr().isoformat(timespec="seconds")
        try:
            gefunden = freigaben(self.quelle)
        except FreigabeFehler as fehler:
            self._merken(geprueft=wann, fehler=str(fehler))
            return
        self._merken(geprueft=wann, fehler=None,
                     freigaben=[asdict(f) for f in gefunden[:GEMERKT]])

    def beim_start(self) -> None:
        """Wenn die Seite startet: fragen, wenn es faellig ist, und bei «automatisch» holen."""
        modus = self.stellung()
        if modus is not Modus.AUS and self._faellig():
            self.pruefen()
        if modus is Modus.AUTOMATISCH:
            self._im_hintergrund()

    def _faellig(self) -> bool:
        """Ob heute noch nicht gefragt ist -- nach der Uhr dieses Rechners."""
        geprueft = Gemerkt.lesen(self.zustand).geprueft
        return geprueft is None or geprueft.astimezone().date() != self.uhr().astimezone().date()

    def modus(self, modus: Modus) -> None:
        """Stellt den Schalter; bei «automatisch» holt es die neueste Fassung gleich."""
        merken.ergaenzen(self.einstellungen, updates=modus.value)
        if modus is Modus.AUTOMATISCH:
            self._im_hintergrund()

    def angesagt(self, nummer: str) -> None:
        """Haelt fest, dass die Seite Fassung ``nummer`` angesagt hat: nur einmal je Fassung."""
        self._merken(angesagt=nummer)

    # -- Holen ---------------------------------------------------------------

    def holen(self, nummer: str) -> str:
        """
        Holt die Fassung ``nummer`` ins Paket und waehlt sie fuer den
        naechsten Start; liegt sie schon dort, waehlt es sie nur. Gibt in
        einem Satz zurueck, was geschehen ist.
        """
        if nummer in fassungen(self.paket):
            return self.waehlen(nummer)
        freigabe = next((f for f in Gemerkt.lesen(self.zustand).freigaben if f.fassung == nummer),
                        None)
        if freigabe is None:
            raise AktualisierungsFehler(T("Von einer Fassung {nummer} weiss das Programm nichts – "
                                          "zuerst «Jetzt prüfen».", nummer=nummer))
        sperre = sperren(self.programm / HOLT)
        if sperre is None:
            raise AktualisierungsFehler(T("Eben holt schon jemand eine Fassung – gleich nochmals."))
        with sperre:
            # Was ein Abbruch halb liegen liess -- nur, wer holt, legt es an.
            for vorsilbe in HALB:
                for rest in self.programm.glob(vorsilbe + "*"):
                    _loeschen(rest)
            vorher = aktuelle(self.paket)
            self._ins_paket(freigabe)
        for name in fassungen(self.paket):
            if name not in (nummer, vorher, self.laeuft):
                weglegen(self.programm / name)
        return T("Fassung {nummer} ist geholt. Sie läuft, sobald das Programm neu startet: alle "
                 "seine Fenster schliessen und es wieder öffnen.", nummer=nummer)

    def _ins_paket(self, freigabe: Freigabe) -> None:
        """Laedt, prueft und packt die Fassung aus, gibt ihr den Namen und waehlt sie."""
        nummer = freigabe.fassung
        zip_pfad = self.programm / f"{LADEN}{nummer}.zip"
        neu = self.programm / (NEU + nummer)
        try:
            summen = text(self.quelle, freigabe.marke, SUMMEN, SUMMEN_BYTES)
            with open(zip_pfad, "wb") as senke:
                summe = laden(self.quelle, freigabe.marke, ZIP, senke, ZIP_BYTES)
            if summe != _summe(summen, ZIP):
                raise AktualisierungsFehler(
                    T("Das Programm der Fassung {nummer} kam anders an, als seine Prüfsumme sagt "
                      "– nichts geändert. Später nochmals.", nummer=nummer))
            braucht = auspacken(zip_pfad, neu)
            if braucht.get("fassung") != nummer:
                raise AktualisierungsFehler(T("Im Zip der Fassung {nummer} liegt nicht Fassung "
                                              "{nummer} – nichts geändert.", nummer=nummer))
            mitgebracht = merken.lesen(self.paket / MITGEBRACHT)
            grund = unpassend(braucht, mitgebracht)
            if grund is not None:
                self._merken(unpassend={"fassung": nummer, "paket": mitgebracht, "grund": grund})
                raise AktualisierungsFehler(T("Fassung {nummer} braucht ein neues Paket: {grund}.",
                                              nummer=nummer, grund=grund))
            ziel = self.programm / nummer
            if ziel.exists() and not weglegen(ziel):    # halb, sonst stuende sie in fassungen()
                raise AktualisierungsFehler(T("{ziel} liegt im Weg und lässt sich nicht löschen.",
                                              ziel=ziel))
            umbenennen(neu, ziel)
        except OSError as fehler:
            raise AktualisierungsFehler(T("Fassung {nummer} lässt sich nicht ins Paket legen: "
                                          "{grund}.", nummer=nummer,
                                          grund=fehler.strerror or str(fehler))) from None
        finally:
            _loeschen(zip_pfad)
            _loeschen(neu)
        schreiben(self.programm / AKTUELL, nummer + "\n")

    def _im_hintergrund(self) -> None:
        """Holt bei «automatisch» die neueste Fassung, die sich holen laesst, in einem eigenen Faden."""
        nummer = self.lage().holbar
        with self._schloss:
            if nummer is None or self._laedt is not None:
                return
            self._laedt = nummer
        threading.Thread(target=self._still_holen, args=(nummer,), daemon=True).start()

    def _still_holen(self, nummer: str) -> None:
        """Was dabei schiefgeht, steht im Protokoll; der naechste Start versucht es wieder."""
        try:
            print(self.holen(nummer), flush=True)
        except (AktualisierungsFehler, DateiFehler, FreigabeFehler) as fehler:
            print(f"Fassung {nummer} kam nicht: {fehler}", flush=True)
        finally:
            with self._schloss:
                self._laedt = None

    # -- Waehlen -------------------------------------------------------------

    def waehlen(self, nummer: str) -> str:
        """
        Waehlt eine Fassung im Paket fuer den naechsten Start. Kennt sie eine
        aeltere Datenfassung als eine andere im Paket, sagt der Satz, was das
        fuer gespeicherte Dateien heisst.
        """
        vorhanden = fassungen(self.paket)
        if nummer not in vorhanden:
            raise AktualisierungsFehler(T("Fassung {nummer} liegt nicht im Paket.", nummer=nummer))
        schreiben(self.programm / AKTUELL, nummer + "\n")
        satz = T("Beim nächsten Start läuft Fassung {nummer}.", nummer=nummer)
        datenfassungen = {name: merken.lesen(self.programm / name / BRAUCHT).get("datenfassung")
                          for name in vorhanden}
        eigene = datenfassungen[nummer]
        hoechste = max((d for d in datenfassungen.values() if isinstance(d, int)), default=None)
        if isinstance(eigene, int) and hoechste is not None and eigene < hoechste:
            satz = verbunden((satz, T("Sie kennt Datenfassung {eigene}: was eine neuere Fassung "
                                      "schon in Datenfassung {hoechste} gespeichert hat, öffnet "
                                      "sie nicht. Eine Datei, die beim Umschreiben daneben "
                                      "gesichert wurde, schon.", eigene=eigene, hoechste=hoechste)))
        return satz

    # -- Was das Programm sich merkt -----------------------------------------

    def _merken(self, **werte: Any) -> None:
        with self._schloss:
            merken.ergaenzen(self.zustand, **werte)

    def _github_satz(self, lage: Lage) -> str:
        """
        Was GitHub zuletzt gesagt hat, in einem Satz. Wann es fragt, sagt die
        Seite beim Schalter.
        """
        if lage.laedt is not None:
            return T("Fassung {nummer} wird eben geholt …", nummer=lage.laedt)
        if lage.grund is not None:
            return T("Fassung {nummer} ist da, braucht aber ein neues Paket: {grund}. Das ganze "
                     "Paket neu laden, von der Seite der Freigaben.", nummer=lage.neueste,
                     grund=lage.grund)
        gemerkt = lage.gemerkt
        if gemerkt.geprueft is None:
            return T("Noch nicht nach neuen Fassungen gefragt.")
        wann = _wann(gemerkt.geprueft, self.uhr())
        if gemerkt.fehler is not None:
            # Der Fehler ist gespeichert, als Text: er steht in der Sprache von damals.
            return T("Gefragt {wann} – {fehler}", wann=wann, fehler=gemerkt.fehler)
        if lage.neueste is not None:
            return T("Gefragt {wann}: Fassung {nummer} ist da.", wann=wann, nummer=lage.neueste)
        if not gemerkt.freigaben:
            return T("Gefragt {wann}: noch keine Fassung freigegeben.", wann=wann)
        return T("Gefragt {wann}: Fassung {nummer} ist die neueste.", wann=wann,
                 nummer=gemerkt.freigaben[0].fassung)


# ===========================================================================
# Das Zip einer Fassung
# ===========================================================================


def auspacken(zip_pfad: Path, ziel: Path) -> Dict[str, Any]:
    """
    Packt das Programm im Zip nach ``ziel`` aus und gibt zurueck, was es
    braucht (``fassung.json``). Nur gewoehnliche Dateien unter
    :data:`~opencivil.programm.paketordner.OBEN` kommen heraus, keine
    Verknuepfung, kein Pfad hinaus; was anderes darin liegt, bricht ab.
    """
    try:
        archiv = zipfile.ZipFile(zip_pfad)
    except zipfile.BadZipFile:
        raise AktualisierungsFehler(T("Das Zip des Programms ist beschädigt.")) from None
    with archiv:
        eintraege = archiv.infolist()
        if sum(e.file_size for e in eintraege) > AUSGEPACKT_BYTES:
            raise AktualisierungsFehler(T("Das Programm wäre ausgepackt grösser als erwartet."))
        ziel.mkdir()
        for eintrag in eintraege:
            teile = _im_programm(eintrag)
            if eintrag.is_dir() or not teile:
                continue
            pfad = ziel.joinpath(*teile)
            try:
                pfad.parent.mkdir(parents=True, exist_ok=True)
                with archiv.open(eintrag) as quelle, open(pfad, "xb") as senke:
                    shutil.copyfileobj(quelle, senke)
            except (zipfile.BadZipFile, EOFError, FileExistsError, NotADirectoryError):
                raise AktualisierungsFehler(T("Das Zip des Programms ist beschädigt, bei "
                                              "«{name}».", name=eintrag.filename)) from None
    if not (ziel / "opencivil").is_dir():
        raise AktualisierungsFehler(T("Im Zip liegt kein Programm."))
    return merken.lesen(ziel / BRAUCHT)


def _im_programm(eintrag: zipfile.ZipInfo) -> tuple:
    """Wohin ein Eintrag des Zips gehoert, unter :data:`OBEN` -- oder es bricht ab."""
    name = eintrag.filename
    teile = PurePosixPath(name).parts
    art = stat.S_IFMT(eintrag.external_attr >> 16)
    if (name.startswith("/") or "\\" in name or not teile or teile[0] != OBEN
            or any(t == ".." or ":" in t for t in teile)
            or art not in (0, stat.S_IFREG, stat.S_IFDIR)):
        raise AktualisierungsFehler(T("Im Zip liegt etwas, das nicht ins Programm gehört: "
                                      "«{name}».", name=name))
    return teile[1:]


def unpassend(braucht: Dict[str, Any], mitgebracht: Dict[str, Any]) -> Optional[str]:
    """
    Warum eine Fassung, die ``braucht``, nicht zum Paket passt, das
    ``mitgebracht`` hat -- ``None``, wo sie passt: dasselbe Python bis auf
    die letzte Zahl, dasselbe Pyodide.
    """
    python = ".".join(str(mitgebracht.get("python", "")).split(".")[:2])
    if braucht.get("python") != python:
        if not python:
            return T("sie rechnet mit Python {braucht}, im Paket ist keines genannt",
                     braucht=braucht.get("python"))
        return T("sie rechnet mit Python {braucht}, im Paket ist Python {python}",
                 braucht=braucht.get("python"), python=python)
    if braucht.get("pyodide") != mitgebracht.get("pyodide"):
        return T("sie braucht für die App «Python» ein anderes Pyodide, als im Paket liegt")
    return None


def _summe(summen: str, name: str) -> str:
    """Die Pruefsumme von ``name`` in einer Liste, wie ``sha256sum`` sie schreibt."""
    for zeile in summen.splitlines():
        teile = zeile.split()
        if len(teile) == 2 and teile[1].lstrip("*") == name and re.fullmatch(r"[0-9a-f]{64}", teile[0]):
            return teile[0]
    raise AktualisierungsFehler(T("In «{summen}» fehlt die Prüfsumme von «{name}».",
                                  summen=SUMMEN, name=name))


def _loeschen(pfad: Path) -> None:
    if pfad.is_dir() and not pfad.is_symlink():
        shutil.rmtree(pfad, ignore_errors=True)
    else:
        pfad.unlink(missing_ok=True)


# ===========================================================================
# Was das Programm sich merkt, gelesen
# ===========================================================================


def _freigaben(liste: Any) -> Tuple[Freigabe, ...]:
    """
    Die Freigaben, die sich das Programm gemerkt hat, die neueste zuerst --
    was nicht taugt, nicht. Was eine neu bringt, steht je Sprache da; bis
    2026-12-12 merkte es sich nur die deutschen Sätze, als Liste.
    """
    gefunden = []
    for eintrag in liste if isinstance(liste, list) else ():
        neu = eintrag.get("neu") if isinstance(eintrag, dict) else None
        if isinstance(neu, list):
            neu = {"de": neu} if neu else {}
        if not isinstance(neu, dict) or not all(
                isinstance(s, str) and isinstance(t, list) and all(isinstance(z, str) for z in t)
                for s, t in neu.items()):
            continue
        try:
            freigabe = Freigabe(eintrag["fassung"], eintrag["marke"],
                                {s: tuple(t) for s, t in neu.items()})
            if fassung.marke(freigabe.fassung) != freigabe.marke:
                continue
        except (KeyError, TypeError, ValueError):
            continue
        gefunden.append(freigabe)
    return tuple(sorted(gefunden, key=lambda f: fassung.zahlen(f.fassung), reverse=True))


def _text(wert: Any) -> Optional[str]:
    return wert if isinstance(wert, str) else None


def _zeit(wert: Any) -> Optional[datetime]:
    """Eine Zeit, wie das Programm sie ablegt -- ``None``, wo keine taugt."""
    try:
        zeit = datetime.fromisoformat(wert) if isinstance(wert, str) else None
    except ValueError:
        return None
    return zeit if zeit is not None and zeit.tzinfo is not None else None


def _wann(zeit: datetime, jetzt: datetime) -> str:
    """«heute um 10:05», sonst «am 4.12.2026 um 10:05» -- in der Zeit dieses Rechners."""
    hier = zeit.astimezone()
    if hier.date() == jetzt.astimezone().date():
        return T("heute um {zeit}", zeit=f"{hier:%H:%M}")
    return T("am {tag}.{monat}.{jahr} um {zeit}", tag=hier.day, monat=hier.month, jahr=hier.year,
             zeit=f"{hier:%H:%M}")

