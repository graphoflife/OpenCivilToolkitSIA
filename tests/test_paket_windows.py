"""
Das Paket für Windows (tests/systempakete.py): ein Zip, die Starter und das
LIESMICH mit den Zeilenenden von Windows, das eingebettete Python von
python.org unverändert, mit dem Python ohne Konsole für das Startmenü.
"""

import unittest

from tests import systempakete


class TestWindows(systempakete.PaketTest):

    SYSTEM = "windows-x86_64"
    ZEILENENDE = b"\r\n"
    RECHTE_START = 0o644
    ZEICHEN = b"\x00\x00\x01\x00"
    BLEIBT = ("python.exe", "pythonw.exe", "python314.dll", "python314.zip", "python314._pth",
              "_ctypes.pyd", "_ssl.pyd", "libssl-3.dll", "vcruntime140.dll")


if __name__ == "__main__":
    unittest.main()
