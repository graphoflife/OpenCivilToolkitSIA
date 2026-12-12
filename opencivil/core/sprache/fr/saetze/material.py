# Die Sätze aus opencivil/material/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "{art:m=Neuer|f=Neue|n=Neues} {art}": "{art:m=Nouveau|m'=Nouvel|f=Nouvelle} {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}": "{art:Sg} {art:m=personnalisé|f=personnalisée}",
    "{art:einen}": "{art:un}",
    "{art:keinen}": "{art:aucun}",
    "{art:kein}": "{art:aucun}",
    "{arten:kein}": "{arten:aucun}",
}
