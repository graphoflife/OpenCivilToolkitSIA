# Die Sätze aus opencivil/material/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "{art:m=Neuer|f=Neue|n=Neues} {art}": "{art:m=Nuovo|f=Nuova} {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}": "{art:Sg} {art:m=personalizzato|f=personalizzata}",
    "{art:einen}": "{art:un}",
    "{art:keinen}": "{art:nessun}",
    "{art:kein}": "{art:nessun}",
    "{arten:kein}": "{arten:nessun}",
}
