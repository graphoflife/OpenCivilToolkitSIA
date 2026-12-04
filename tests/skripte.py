"""
Die Skripte unter werkzeug/ als Module, für die Tests. Geladen über ihren
Pfad und nicht mit «import werkzeug.…»: ``werkzeug/`` hat kein
``__init__.py``, und ein fremdes Paket gleichen Namens, irgendwo
installiert, ginge ihm vor.
"""

import importlib.util
from pathlib import Path
from types import ModuleType

WURZEL = Path(__file__).resolve().parents[1]


def skript(name: str) -> ModuleType:
    """``skript("paket")`` ist ``werkzeug/paket.py``, frisch geladen."""
    spec = importlib.util.spec_from_file_location(f"werkzeug_{name}",
                                                  WURZEL / "werkzeug" / f"{name}.py")
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul
