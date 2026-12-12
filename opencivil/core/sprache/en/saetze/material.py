# Die Sätze aus opencivil/material/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "{art:m=Neuer|f=Neue|n=Neues} {art}": "New {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}": "Custom {art}",
    "{art:einen}": "{art:a}",
    "{art:keinen}": "no {art}",
    "{art:kein}": "no {art}",
    "{arten:kein}": "no {arten}",
}
