"""
Die Beispiele der Querschnittsanalyse rechnen geladen wie in ihrer Quelle
(``test_beispielsammlung.py``) -- in einer eigenen Datei, weil sie lange
rechnen: so laufen sie neben den anderen (tests.alle).
"""

import unittest

from tests.test_beispielsammlung import wie_in_der_quelle


class TestRechnetWieDieQuelle(unittest.TestCase):
    def test_querschnittsanalysen(self):
        wie_in_der_quelle(self, ("querschnittsanalysen",))


if __name__ == "__main__":
    unittest.main()
