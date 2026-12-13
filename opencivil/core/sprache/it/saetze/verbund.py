# Die Sätze aus opencivil/verbund/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Knicklänge L_K,{achse} = {L_K:.2f} m ist länger als die Stütze, L = {fall.L:.2f} m: "
        "unverschieblich gehalten, wie (24) es verlangt, ist sie höchstens so lang (5.3.4.1). Die "
        "Länge der Stütze angeben."):
        (
            "[Knicklänge:Il] L_K,{achse} = {L_K:.2f} m supera la lunghezza [Stütze:del], L = "
            "{fall.L:.2f} m: con le estremità impedite di traslare, come richiede (24), non può "
            "essere più lunga (5.3.4.1). Indicare la lunghezza [Stütze:del]."),
    "Einfeld": "[Feld:Sg] singola",
    "Einfeld auf zwei Auflagern: gerechnet wird mit der Spannweite L.":
        "[Feld:Sg] singola su due [Auflager:pl]: si calcola con [Spannweite:il] L.",
    "Endfeld": "[Feld:Sg] di estremità",
    "Endfeld einer durchlaufenden Decke: gerechnet wird mit 0.9 L.":
        "[Feld:Sg] di estremità di [Decke:un] continuo: si calcola con 0.9 L.",
    "Gleichmässig über die ganze Spannweite verteilt: die Schublänge ist L/4.":
        (
            "Distribuito uniformemente su tutta [Spannweite:il]: [Spannweite:il] di [Schub:sg] è "
            "L/4."),
    "Innenfeld": "[Feld:Sg] interna",
    "Innenfeld einer durchlaufenden Decke: gerechnet wird mit 0.8 L.":
        "[Feld:Sg] interna di [Decke:un] continuo: si calcola con 0.8 L.",
    (
        "Zwei gleiche Einzellasten, symmetrisch im Feld: die Schublänge ist ihr Abstand a vom "
        "nächsten Auflager."):
        (
            "Due [Einzellast:pl] uguali, simmetrici [Feld:nel]: [Spannweite:il] di [Schub:sg] è la"
            " loro distanza a [Auflager:dal] più vicino."),
    "gleichmässig": "uniforme",
    "zwei Einzellasten": "due [Einzellast:pl]",
    (
        "λ̄_{k.achse} = {k.lam:.2f} liegt über {LAMBDA_BIS:g}: dort endet das vereinfachte "
        "Verfahren der Norm (5.3.2.1), ein anderes rechnet das Werkzeug nicht."):
        (
            "λ̄_{k.achse} = {k.lam:.2f} supera {LAMBDA_BIS:g}: lì termina [Verfahren:il] "
            "semplificato [Norm:del] (5.3.2.1), e lo strumento non ne calcola altri."),
}
