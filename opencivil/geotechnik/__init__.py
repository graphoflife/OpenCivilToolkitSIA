"""
opencivil/geotechnik -- Nachweise im Baugrund.

* :mod:`~opencivil.geotechnik.fundament` -- ein Flachfundament: seine
  Vorgaben, die Bemessungswerte des Bodens und was seine zwei Nachweise
  teilen.
* :mod:`~opencivil.geotechnik.grundbruch` -- der Grundbruchwiderstand N_Rd
  nach der erweiterten Tragfähigkeitsformel.
* :mod:`~opencivil.geotechnik.gleiten` -- der Gleitwiderstand T_Rd in der
  Sohle.
* :mod:`~opencivil.geotechnik.tragfaehigkeit` -- die Tragfähigkeitsfaktoren
  N_q und N_c, die Fundament und Pfahl teilen.
* :mod:`~opencivil.geotechnik.setzung` -- ein Flachfundament auf
  geschichtetem Baugrund: die Setzung aus Wieder- und Erstbelastung, mit dem
  Einflussfaktor nach Boussinesq, gegen die zulässige Setzung.
* :mod:`~opencivil.geotechnik.verhalten` -- wie ein Boden trägt, drainiert
  oder undrainiert: der Schalter, den Grundbruch und Pfahl teilen.
* :mod:`~opencivil.geotechnik.boden` -- die Zahlen eines Bodens, eines
  Materials, in der Rechnung eines Bauteils: je Zahl eine Zeile der
  Herleitung, die den Boden nennt.
* :mod:`~opencivil.geotechnik.profil` -- die Schichten untereinander, mit
  ihren Raumlasten über und unter dem Grundwasser: die Spannungen in jeder
  Tiefe, für Pfahl und Böschung.
* :mod:`~opencivil.geotechnik.wasser` -- die Raumlast des Grundwassers,
  einer Flüssigkeit.
"""
