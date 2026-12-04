"""
opencivil/programm/windows.py -- was das Programm nur unter Windows braucht.

VERANTWORTUNG:
Was Python unter Windows nicht von sich aus kann, ueber ``ctypes`` aus der
Standardbibliothek: wo die Dokumente des Benutzers liegen
(:func:`dokumente`), eine Verknuepfung im Startmenue schreiben und lesen
(:func:`verknuepfung_schreiben`, :func:`verknuepfung_lesen`), und die Marke
«aus dem Internet» von den Dateien des Pakets nehmen
(:func:`herkunft_entfernen`).

Das Modul laedt auf jedem System, damit ein Test unter Linux die Wege
ersetzen kann, die hierher fuehren; rufen laesst sich nur unter Windows,
was das System selbst tun muss. Geprueft wird es auf den Rechnern von
GitHub (:mod:`~opencivil.programm.system`).

DIE MARKE «AUS DEM INTERNET»:
Was der Browser laedt und der Explorer auspackt, traegt sie, in einem
zweiten Datenstrom jeder Datei («Zone.Identifier»). Startet man so eine
Datei, fragt Windows, ob man sie wirklich ausfuehren will -- einmal ist
das richtig, beim ersten Start des Pakets. Danach fragte es bei jedem
Start aus dem Startmenue wieder. Darum nimmt das Programm sie seinem Paket
ab, sobald es einmal laeuft, wie ``Unblock-File`` es taete -- nur seinem
eigenen Ordner, nie einem anderen.
"""

from __future__ import annotations

import ctypes
import os
import uuid
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator, List, Optional, Tuple

#: Wo der zweite Datenstrom mit der Herkunft einer Datei liegt.
HERKUNFT = ":Zone.Identifier"

#: Der Ordner der Dokumente, wie Windows ihn kennt -- auch, wo OneDrive ihn verlegt hat.
FOLDERID_DOCUMENTS = "{FDD39AD0-238F-46AF-ADB4-6C85480369C7}"

#: Eine Verknuepfung als COM-Objekt, und die beiden Seiten, ueber die das Programm sie anspricht.
CLSID_SHELLLINK = "{00021401-0000-0000-C000-000000000046}"
IID_ISHELLLINKW = "{000214F9-0000-0000-C000-000000000046}"
IID_IPERSISTFILE = "{0000010B-0000-0000-C000-000000000046}"

#: Die Stellen der Methoden in der Tabelle eines COM-Objekts (ShObjIdl_core.h, ObjIdl.h).
_QUERY_INTERFACE, _RELEASE = 0, 2
_GET_PATH, _GET_ARGUMENTS, _SET_DESCRIPTION, _SET_WORKING_DIRECTORY = 3, 10, 7, 9
_SET_ARGUMENTS, _SET_ICON_LOCATION, _SET_PATH = 11, 17, 20
_LOAD, _SAVE = 5, 6

#: Den Pfad lesen, wie er dasteht, ohne ihn aufzuloesen; nur lesen.
_SLGP_RAWPATH = 4
_STGM_READ = 0

#: Wie lang ein Pfad in einer Verknuepfung sein kann, in Zeichen.
_LAENGE = 32768


class _Guid(ctypes.Structure):
    _fields_ = [("Data1", ctypes.c_uint32), ("Data2", ctypes.c_uint16),
                ("Data3", ctypes.c_uint16), ("Data4", ctypes.c_ubyte * 8)]


def _guid(text: str) -> _Guid:
    return _Guid.from_buffer_copy(uuid.UUID(text).bytes_le)


def dokumente() -> Optional[Path]:
    """Der Ordner der Dokumente des Benutzers -- ``None``, wo Windows ihn nicht nennt."""
    try:
        shell32, ole32 = ctypes.WinDLL("shell32"), ctypes.WinDLL("ole32")
    except (AttributeError, OSError):       # kein Windows
        return None
    holen = shell32.SHGetKnownFolderPath
    holen.argtypes = [ctypes.POINTER(_Guid), ctypes.c_uint32, ctypes.c_void_p,
                      ctypes.POINTER(ctypes.c_void_p)]
    holen.restype = ctypes.c_long
    zeiger = ctypes.c_void_p()
    if holen(ctypes.byref(_guid(FOLDERID_DOCUMENTS)), 0, None, ctypes.byref(zeiger)) != 0:
        return None
    try:
        return Path(ctypes.wstring_at(zeiger.value))
    finally:
        ole32.CoTaskMemFree(zeiger)


def herkunft_entfernen(ordner: Path) -> int:
    """
    Nimmt jeder Datei unter ``ordner`` die Marke «aus dem Internet»
    (Dateikopf) und gibt zurueck, wie vielen. Anderswo als unter Windows
    gibt es sie nicht: 0.
    """
    if os.name != "nt":
        return 0
    zahl = 0
    for wurzel, _, namen in os.walk(ordner):
        for name in namen:
            try:
                os.remove(os.path.join(wurzel, name) + HERKUNFT)
            except OSError:
                continue
            zahl += 1
    return zahl


def hat_herkunft(datei: Path) -> bool:
    """Ob ``datei`` die Marke «aus dem Internet» traegt."""
    return os.name == "nt" and os.path.exists(str(datei) + HERKUNFT)


# ===========================================================================
# Eine Verknuepfung im Startmenue
# ===========================================================================


def verknuepfung_schreiben(datei: Path, ziel: str, argumente: str, ordner: str,
                           zeichen: str, beschreibung: str) -> None:
    """
    Schreibt die Verknuepfung ``datei``: sie startet ``ziel`` mit
    ``argumente`` im Ordner ``ordner``, mit dem Zeichen aus der Datei
    ``zeichen``. Was nicht geht, sagt ein ``OSError``.
    """
    datei.parent.mkdir(parents=True, exist_ok=True)
    with _com():
        verknuepfung = _Objekt.erzeugen(CLSID_SHELLLINK, IID_ISHELLLINKW)
        try:
            for stelle, wert in ((_SET_PATH, ziel), (_SET_ARGUMENTS, argumente),
                                 (_SET_WORKING_DIRECTORY, ordner),
                                 (_SET_DESCRIPTION, beschreibung)):
                verknuepfung.rufen(stelle, [ctypes.c_wchar_p], wert)
            verknuepfung.rufen(_SET_ICON_LOCATION, [ctypes.c_wchar_p, ctypes.c_int], zeichen, 0)
            speicher = verknuepfung.abfragen(IID_IPERSISTFILE)
            try:
                speicher.rufen(_SAVE, [ctypes.c_wchar_p, ctypes.c_int], str(datei), 1)
            finally:
                speicher.freigeben()
        finally:
            verknuepfung.freigeben()


def verknuepfung_lesen(datei: Path) -> Optional[Tuple[str, str]]:
    """Was die Verknuepfung ``datei`` startet und mit welchen Argumenten -- ``None``, wo keine taugt."""
    if not datei.is_file():
        return None
    try:
        with _com():
            verknuepfung = _Objekt.erzeugen(CLSID_SHELLLINK, IID_ISHELLLINKW)
            try:
                speicher = verknuepfung.abfragen(IID_IPERSISTFILE)
                try:
                    speicher.rufen(_LOAD, [ctypes.c_wchar_p, ctypes.c_uint32], str(datei),
                                   _STGM_READ)
                finally:
                    speicher.freigeben()
                puffer = ctypes.create_unicode_buffer(_LAENGE)
                verknuepfung.rufen(_GET_PATH, [ctypes.POINTER(ctypes.c_wchar), ctypes.c_int,
                                               ctypes.c_void_p, ctypes.c_uint32],
                                   puffer, _LAENGE, None, _SLGP_RAWPATH)
                ziel = puffer.value
                verknuepfung.rufen(_GET_ARGUMENTS, [ctypes.POINTER(ctypes.c_wchar), ctypes.c_int],
                                   puffer, _LAENGE)
                return ziel, puffer.value
            finally:
                verknuepfung.freigeben()
    except OSError:
        return None


@contextmanager
def _com() -> Iterator[None]:
    """COM fuer diesen Faden -- jeder Faden des Servers braucht es, und jeder gibt es wieder frei."""
    ole32 = ctypes.WinDLL("ole32")
    ergebnis = ole32.CoInitializeEx(None, 2)        # COINIT_APARTMENTTHREADED
    try:
        yield
    finally:
        if ergebnis in (0, 1):                      # S_OK, S_FALSE: dann auch freigeben
            ole32.CoUninitialize()


class _Objekt:
    """Ein COM-Objekt: seine Methoden, nach ihrer Stelle in seiner Tabelle aufgerufen."""

    def __init__(self, zeiger: ctypes.c_void_p) -> None:
        self.zeiger = zeiger

    @classmethod
    def erzeugen(cls, klasse: str, seite: str) -> "_Objekt":
        zeiger = ctypes.c_void_p()
        ole32 = ctypes.WinDLL("ole32")
        ole32.CoCreateInstance.restype = ctypes.HRESULT      # ein Fehler wird ein OSError
        ole32.CoCreateInstance(ctypes.byref(_guid(klasse)), None, 1,     # CLSCTX_INPROC_SERVER
                               ctypes.byref(_guid(seite)), ctypes.byref(zeiger))
        return cls(zeiger)

    def rufen(self, stelle: int, typen: List[type], *argumente, ergebnis=None) -> int:
        tabelle = ctypes.cast(self.zeiger, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p)))
        methode = ctypes.WINFUNCTYPE(ergebnis or ctypes.HRESULT, ctypes.c_void_p,
                                     *typen)(tabelle.contents[stelle])
        return methode(self.zeiger, *argumente)

    def abfragen(self, seite: str) -> "_Objekt":
        andere = ctypes.c_void_p()
        self.rufen(_QUERY_INTERFACE, [ctypes.c_void_p, ctypes.c_void_p],
                   ctypes.byref(_guid(seite)), ctypes.byref(andere))
        return _Objekt(andere)

    def freigeben(self) -> None:
        self.rufen(_RELEASE, [], ergebnis=ctypes.c_ulong)
