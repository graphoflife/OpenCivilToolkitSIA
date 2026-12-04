"""Das Paket für den Mac mit Intel-Prozessor: wie das für den Apple-Chip (test_paket_mac)."""

import unittest

from tests import test_paket_mac


class TestMacIntel(test_paket_mac.TestMac):

    SYSTEM = "mac-x86_64"


if __name__ == "__main__":
    unittest.main()
