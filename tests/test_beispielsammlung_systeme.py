"""
Die Beispiele der Balkensysteme, eben und im Raum, rechnen geladen wie in
ihrer Quelle (``test_beispielsammlung.py``) -- in einer eigenen Datei, weil
sie lange rechnen: so laufen sie neben den anderen (tests.alle).
"""

import unittest

from tests.test_beispielsammlung import wie_in_der_quelle


class TestRechnetWieDieQuelle(unittest.TestCase):
    def test_balkensysteme(self):
        wie_in_der_quelle(self, ("balkensysteme", "balkensysteme3d"))


if __name__ == "__main__":
    unittest.main()
