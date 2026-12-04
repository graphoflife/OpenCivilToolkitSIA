"""
start.py -- startet ein Modul von OpenCivilToolkitSIA aus diesem Ordner.

    python/bin/python3 -I -X utf8 start.py opencivil.programm   # das Programm
    python/bin/python3 -I -X utf8 start.py opencivil.mcp        # der Zugang für MCP

So rufen es die Starter daneben auf. Mit ``-I`` kommt nichts von aussen ins
Programm: kein PYTHONPATH, keine Pakete des Benutzers und nicht der Ordner,
in dem es startet. Gefunden wird nur, was unter ``programm/`` liegt.
"""

import runpy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "programm"))
runpy.run_module(sys.argv.pop(1), run_name="__main__", alter_sys=True)
