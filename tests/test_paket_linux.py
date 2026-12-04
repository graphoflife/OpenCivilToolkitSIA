"""Das Paket für Linux (tests/systempakete.py): ein tar.gz, das Python darin verknüpft wie im Archiv."""

import unittest

from tests import systempakete


class TestLinux(systempakete.PaketTest):

    SYSTEM = "linux-x86_64"
    ZEICHEN = b"<svg"
    BLEIBT = ("bin/python3.14", "lib/python3.14/json/__init__.py",
              "lib/python3.14/lib-dynload/_dbm.cpython-314-x86_64-linux-gnu.so")
    VERKNUEPFT = ("python/bin/python", "python/bin/python3")


if __name__ == "__main__":
    unittest.main()
