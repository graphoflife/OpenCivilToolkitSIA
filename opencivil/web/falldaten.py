"""
opencivil/web/falldaten.py -- Lastfälle und Kombinationen, wie die Fenster beider sie zeigen.

VERANTWORTUNG:
Was die Seite an einem Lastfall, einer Kombination und einem Diagramm wählen
lässt (:func:`katalog`), und was sich an einem Bauteil selbst bildete
(:func:`automatik`): je Lastfall seine Beiwerte und je Kombination ihr Name,
wofür sie gilt und ihre Beiwerte. Die Seite rechnet davon nichts, sie zeigt
es nur; gespeichert ist es nirgends.
"""

from __future__ import annotations

from typing import Any, Dict, Mapping, Optional

from opencivil.core.sprache import T, verbunden
from opencivil.core.wahl import Wahl, stellungen
from opencivil.einwirkungen.kombinationen import (
    GAMMA_G_INF, GAMMA_G_SUP, Einwirkung, Einwirkungsfall, Gebildet, Grenzzustand,
)
from opencivil.einwirkungen.nutzlast import Kategorie
from opencivil.stabwerk.umhuellende import Umfang


def katalog() -> Dict[str, Any]:
    """Die Stellungen der Schalter: Einwirkung und Kategorie am Lastfall, Art an der Kombination."""
    return {
        # «noch offen» ist keine Wahl: dann ist im Schalter keine Stellung an.
        "einwirkungen": stellungen([e for e in Einwirkung if e is not Einwirkung.OFFEN]),
        "kategorien": stellungen(Kategorie, beschriftung=lambda k: verbunden((k.value, k.beschriftung), " ")),
        "arten": stellungen(Grenzzustand),
        # Was an einem Diagramm ausser einem einzelnen Fall zu wählen ist.
        "umhuellende": stellungen(Umfang, eigen=lambda u: u is Umfang.EIGEN,
                                  arten=lambda u: [a.value for a in u.arten]),
    }


def automatik(gebildet: Optional[Gebildet], arten: Mapping[Grenzzustand, Wahl]
              ) -> Optional[Dict[str, Any]]:
    """
    ``None``, wo alle Kombinationen von Hand sind. Sonst ``grund``, warum
    sich keine bilden -- leer, wo nichts fehlt --, ``lastfaelle`` je Kennung
    ``{text, gebaeude}``: ihre Beiwerte und das Gebäude, von dem die Höhe des
    Schnees kommt; und ``kombinationen``, je ``{kennung, name, art, gruppe,
    faktoren}`` -- ``art``, wie dieses Bauteil sie nennt, ``gruppe``, unter
    welchem Titel sie steht.
    """
    if gebildet is None:
        return None
    return {
        "grund": gebildet.grund,
        "lastfaelle": {f.kennung: {"text": _beiwerte(f), "gebaeude": f.gebaeude}
                       for f in gebildet.faelle},
        "kombinationen": [{"kennung": k.kennung, "name": k.name, "art": arten[k.art].value,
                           "gruppe": k.art.titel, "faktoren": k.faktoren}
                          for k in gebildet.kombinationen],
    }


def _beiwerte(f: Einwirkungsfall) -> str:
    if f.staendig:
        return T("γ {sup:.2f} oder {inf:.2f}", sup=GAMMA_G_SUP, inf=GAMMA_G_INF)
    text = T("γ {gamma:.2f} · ψ₀ {psi_0:.2f} · ψ₁ {psi_1:.2f} · ψ₂ {psi_2:.2f}", gamma=f.gamma,
             **{f"psi_{i}": psi for i, psi in enumerate(f.psi)})
    return verbunden([text, f.herkunft], " – ") if f.herkunft else text
