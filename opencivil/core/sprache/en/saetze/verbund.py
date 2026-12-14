# Die Sätze aus opencivil/verbund/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Knicklänge L_K,{achse} = {L_K:.2f} m ist länger als die Stütze, L = {fall.L:.2f} m: "
        "unverschieblich gehalten, wie (24) es verlangt, ist sie höchstens so lang (5.3.4.1). Die "
        "Länge der Stütze angeben."):
        (
            "The [Knicklänge:sg] L_K,{achse} = {L_K:.2f} m is longer than the [Stütze:sg], L = "
            "{fall.L:.2f} m: held against sway, as (24) requires, it is at most that long "
            "(5.3.4.1). Enter the length of the [Stütze:sg]."),
    "Einfeld": "Single [Feld:sg]",
    "Einfeld auf zwei Auflagern: gerechnet wird mit der Spannweite L.":
        "Single [Feld:sg] on two [Auflager:pl]: the [Berechnung:sg] uses the [Spannweite:sg] L.",
    "Endfeld": "End [Feld:sg]",
    "Endfeld einer durchlaufenden Decke: gerechnet wird mit 0.9 L.":
        "End [Feld:sg] of a continuous [Decke:sg]: the [Berechnung:sg] uses 0.9 L.",
    "Gleichmässig über die ganze Spannweite verteilt: die Schublänge ist L/4.":
        (
            "Uniformly distributed over the whole [Spannweite:sg]: the [Schub:sg] [Spannweite:sg] "
            "is L/4."),
    "Innenfeld": "Interior [Feld:sg]",
    "Innenfeld einer durchlaufenden Decke: gerechnet wird mit 0.8 L.":
        "Interior [Feld:sg] of a continuous [Decke:sg]: the [Berechnung:sg] uses 0.8 L.",
    (
        "Zwei gleiche Einzellasten, symmetrisch im Feld: die Schublänge ist ihr Abstand a vom "
        "nächsten Auflager."):
        (
            "Two equal [Einzellast:pl], symmetrical in the [Feld:sg]: the [Schub:sg] "
            "[Spannweite:sg] is their distance a from the nearest [Auflager:sg]."),
    "gleichmässig": "uniform",
    "zwei Einzellasten": "two [Einzellast:pl]",
    (
        "λ̄_{k.achse} = {k.lam:.2f} liegt über {LAMBDA_BIS:g}: dort endet das vereinfachte "
        "Verfahren der Norm (5.3.2.1), ein anderes rechnet das Werkzeug nicht."):
        (
            "λ̄_{k.achse} = {k.lam:.2f} exceeds {LAMBDA_BIS:g}: the simplified [Verfahren:sg] of "
            "the [Norm:sg] ends there (5.3.2.1), and the tool does not calculate any other."),
    (
        "Je Lastfall tragen die Dübel bis zum Momentennullpunkt N · P_Rd: das Werkzeug prüft den "
        "Verdübelungsgrad (29) und rechnet, wo die Dübel nicht reichen, mit Teilverdübelung "
        "(6.1.1.6)."):
        (
            "For each [Lastfall:sg], the [Dübel:pl] up to the point of zero [Moment:sg] carry N · "
            "P_Rd: the tool checks the degree of [Verdübelung:sg] (29) and, where the [Dübel:pl] "
            "are insufficient, calculates with partial [Verdübelung:sg] (6.1.1.6)."),
    (
        "Stahl und Beton tragen zusammen, ohne Schlupf, wie 5.1.2.1 es annimmt – ob Dübel dafür "
        "reichen, prüft das Werkzeug nicht."):
        (
            "Steel and [Beton:sg] act together, without slip, as 5.1.2.1 assumes – the tool does "
            "not check whether the [Dübel:pl] are sufficient for this."),
    (
        "Tabelle 7 kennt diesen Querschnitt nicht. Als Verbundstütze rechnet das Werkzeug ein "
        "einziges I-Profil oder Rohr aus der Profiltabelle: ganz einbetoniert, nur zwischen den "
        "Flanschen betoniert oder als Rohr mit Beton gefüllt, ohne Beton daneben."):
        (
            "Table 7 does not cover this [Querschnitt:sg]. As a [Verbundstütze:sg], the tool "
            "calculates a single I-[Profil:sg] or [Rohr:sg] from the [Profil:sg] table: fully "
            "encased, concreted only between the [Flansch:pl] or as a [Rohr:sg] filled with "
            "[Beton:sg], without [Beton:sg] alongside."),
    (
        "x_p/h liegt über 0.4, wo Figur 1 endet: dort rechnet das Werkzeug den Biegewiderstand "
        "nicht (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "x_p/h exceeds 0.4, where Figure 1 ends: there the tool does not calculate the "
            "[Biegewiderstand:sg] (by default, not looked up)."),
    (
        "{zeichen} = {wert:.1f} über {grenze:.1f} nach Tabelle 6: das lokale Beulen rechnet das "
        "Werkzeug bei Verbundstützen nicht (5.3.1.6)."):
        (
            "{zeichen} = {wert:.1f} above {grenze:.1f} according to Table 6: the tool does not "
            "calculate local [Beulen:sg] for [Verbundstütze:pl] (5.3.1.6)."),
    "{angaben} {n:fehlt|fehlen}": "{angaben} {n:is|are} missing",
}
