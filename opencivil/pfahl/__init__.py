"""
opencivil/pfahl -- ein Einzelpfahl nach SIA 267:2013, Kapitel 9.

* :mod:`~opencivil.pfahl.pfahl` -- der Pfahl: Bohr- oder Mikropfahl, Masse,
  Querschnitt, Grundwasser und Beiwerte, als Vorgaben im Rechenwerk.
* :mod:`~opencivil.pfahl.boden` -- die Schichten des Baugrunds, je mit
  ihrem Boden; die Spannungen darin und die Stücke des Mantels rechnet
  :mod:`~opencivil.geotechnik.profil`.
* :mod:`~opencivil.pfahl.buch` -- die Zahlen des Buches von Lang, Huder,
  Amann und Puzrin: Bilder 12.4 und 12.5, örtliches Abscheren, K_0.
* :mod:`~opencivil.pfahl.achse` -- was beide Nachweise längs der Achse
  teilen: je Kombination Druck oder Zug gegen den Widerstand.
* :mod:`~opencivil.pfahl.aussen` -- der äussere Widerstand: Mantel und Fuss.
* :mod:`~opencivil.pfahl.innen` -- der innere Widerstand: der Querschnitt.
* :mod:`~opencivil.pfahl.steifigkeit` -- der Pfahl als Stab auf Federn: die
  Federn des Bodens, die Federn am Kopf und je Kombination die Verläufe.
* :mod:`~opencivil.pfahl.bettung` -- der gebettete Stab, längs und quer, mit
  den Elementen und Verläufen des Stabwerks gelöst.
* :mod:`~opencivil.pfahl.uebersicht` -- was über der Nachweistabelle steht.
"""
