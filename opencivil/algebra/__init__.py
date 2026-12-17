"""
opencivil/algebra -- genau rechnen, ohne Rundung und ohne fremde Pakete.

VERANTWORTUNG:
Das Balkensystem analytisch gibt Formeln statt Zahlen: ``qL²/8`` statt
``12.5 kNm``. Dafuer rechnet es genau, mit Bruechen, Quadratwurzeln und
Polynomen in den Zeichen, die allgemein bleiben. Fremde Pakete wie sympy
gibt es nicht (Arbeitsweise); was es braucht, steht hier, eins auf dem
anderen:

- :mod:`~opencivil.algebra.zahl`: Brueche und Quadratwurzeln, ``3/2 + √2/4``;
- :mod:`~opencivil.algebra.polynom`: Polynome in mehreren Veraenderlichen,
  mit genauem Teilen und groesstem gemeinsamem Teiler;
- :mod:`~opencivil.algebra.quotient`: Brueche zweier Polynome, immer
  gekuerzt, mit Grenzwert und sicherem Vorzeichen;
- :mod:`~opencivil.algebra.nullstellen`: wo ein Polynom in einer
  Veraenderlichen null wird -- genau, wo es geht, sonst eingeschlossen;
- :mod:`~opencivil.algebra.gauss`: lineare Gleichungen mit solchen Bruechen.

Nichts hier weiss von Staeben oder Lasten.
"""

from opencivil.algebra.gauss import Loesung, Singulaer, ZuGross, loese
from opencivil.algebra.nullstellen import Nullstelle, nullstellen
from opencivil.algebra.polynom import EINS, NULL, NichtTeilbar, Polynom, ggt, inhalt, teilen
from opencivil.algebra.quotient import EINSQ, NULLQ, Quotient, Unendlich, als_quotient, grenzwert
from opencivil.algebra.zahl import (
    Koeffizient, Zahl, ZuFein, geteilt, koeffizient, vorzeichen, wurzel,
)

__all__ = [
    "EINS", "EINSQ", "Koeffizient", "Loesung", "NULL", "NULLQ", "NichtTeilbar", "Nullstelle",
    "Polynom", "Quotient", "Singulaer", "Unendlich", "Zahl", "ZuFein", "ZuGross", "als_quotient",
    "geteilt", "ggt", "grenzwert", "inhalt", "koeffizient", "loese", "nullstellen", "teilen",
    "vorzeichen", "wurzel",
]
