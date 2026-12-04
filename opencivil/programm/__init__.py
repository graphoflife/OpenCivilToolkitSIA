"""
opencivil/programm -- das Programm auf dem eigenen Rechner.

VERANTWORTUNG:
Was die Oberflaeche braucht, um als Programm zu laufen, das man aus dem Menue
startet: ein eigenes Fenster (:mod:`opencivil.programm.fenster`), ein
laufendes Programm je Benutzer, das sich beendet, wenn kein Fenster mehr offen
ist (:mod:`opencivil.programm.starter`, :mod:`opencivil.programm.anwesenheit`),
und seine Ordner im Benutzerordner (:mod:`opencivil.programm.pfade`).

Gerechnet wird hier nichts: das Programm ist der Server der Oberflaeche
(:mod:`opencivil.web.server`) mit einigen Wegen mehr.

WARUM «PROGRAMM»:
Im Plan hiess es «die App». Im Code heissen aber schon Platte, Durchstanzen
und die anderen so -- daher hier «Programm», wie das Zip einer Freigabe.

AUFRUF::

    python3 -m opencivil.programm
"""
