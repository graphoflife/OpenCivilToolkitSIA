"""
opencivil/programm -- das Programm auf dem eigenen Rechner.

VERANTWORTUNG:
Was die Oberflaeche braucht, um als Programm zu laufen, das man aus dem Menue
startet: ein eigenes Fenster (:mod:`opencivil.programm.fenster`), ein
laufendes Programm je Benutzer, das sich beendet, wenn kein Fenster mehr offen
ist (:mod:`opencivil.programm.starter`, :mod:`opencivil.programm.anwesenheit`),
den Arbeitsstand als Datei (:mod:`opencivil.programm.arbeitsstand`), seine
Ordner im Benutzerordner (:mod:`opencivil.programm.pfade`) und, aus seinem
Paket, den Eintrag ins Menue und in Claude Desktop
(:mod:`opencivil.programm.einrichtung`) und neue Fassungen von GitHub
(:mod:`opencivil.programm.aktualisieren`, :mod:`opencivil.programm.freigaben`).
Wie das Paket aufgebaut ist, sagt :mod:`opencivil.programm.paketordner`.

Gerechnet wird hier nichts: das Programm ist der Server der Oberflaeche
(:mod:`opencivil.web.server`) mit einigen Wegen mehr.

WARUM «PROGRAMM»:
Im Plan hiess es «die App». Im Code heissen aber schon Platte, Durchstanzen
und die anderen so -- daher hier «Programm», wie das Zip einer Freigabe.

AUFRUF::

    python3 -m opencivil.programm
"""

#: Wie das Programm sich nennt: im Menue, und wenn ein zweiter Start fragt, wer da laeuft.
NAME = "OpenCivilToolkitSIA"
