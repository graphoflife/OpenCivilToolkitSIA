"""
Das Paket für den Mac mit Apple-Chip (tests/systempakete.py): ein Zip ohne
Verknüpfung -- das Python als Datei, wo es im Archiv verknüpft war --, die
Starter ausführbar, wie der Finder sie auspackt.
"""

import unittest

from tests import systempakete


class TestMac(systempakete.PaketTest):

    SYSTEM = "mac-arm64"
    ZEICHEN = b"icns"
    BLEIBT = ("bin/python3", "lib/python3.14/json/__init__.py",
              "lib/python3.14/lib-dynload/_dbm.cpython-314-darwin.so")


if __name__ == "__main__":
    unittest.main()
