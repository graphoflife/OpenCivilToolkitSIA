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
    (
        "Das Rohr «{name}» ist innen leer. Als Verbundstütze rechnet ein gefülltes Rohr: Beton "
        "ganz in seinem Loch und keiner daneben."):
        (
            "The [Rohr:sg] “{name}” is empty inside. A filled [Rohr:sg] counts as "
            "[Verbundstütze:a]: [Beton:sg] completely in its hole and none beside it."),
    (
        "Doppelsymmetrisch muss die Stütze sein (5.3.2.1): der Schwerpunkt von «{name}» liegt "
        "{versatz:.1f} mm neben der Mitte des Profils."):
        (
            "The [Stütze:sg] must be doubly symmetric (5.3.2.1): the [Schwerpunkt:sg] of “{name}” "
            "lies {versatz:.1f} mm beside the centre of the [Profil:sg]."),
    (
        "Doppelsymmetrisch muss die Stütze sein (5.3.2.1): «{name}» liegt nicht symmetrisch zu y "
        "und z, I_yz ist nicht null."):
        (
            "The [Stütze:sg] must be doubly symmetric (5.3.2.1): “{name}” is not symmetric about y"
            " and z, I_yz is not zero."),
    (
        "Ein Blech liegt über Klasse 2: plastisch darf der Verbundquerschnitt so nicht rechnen, "
        "und elastisch nach 5.1.2.4 und 5.1.2.5 rechnet ihn das Werkzeug noch nicht."):
        (
            "[Blech:A] lies above class 2: the composite [Querschnitt:sg] may then not be "
            "calculated plastically, and the tool does not yet calculate it elastically according "
            "to 5.1.2.4 and 5.1.2.5."),
    (
        "Gezogener Betonstahl {liste} ist nicht in der Duktilitätsklasse B oder C: plastisch darf "
        "der Verbundquerschnitt so nicht rechnen (5.1.2.3), und elastisch rechnet ihn das Werkzeug"
        " noch nicht."):
        (
            "[Betonstahl:Sg] {liste} in tension is not in [Duktilität:sg] class B or C: the "
            "composite [Querschnitt:sg] may then not be calculated plastically (5.1.2.3), and the "
            "tool does not yet calculate it elastically."),
    (
        "Mit nur N · P_Rd im Beton trägt der Baustahl N_Ed nicht: die Normalkraft müsste schon am "
        "Momentennullpunkt im Beton stecken, und das rechnet das Werkzeug nicht (nach Vorgabe, "
        "nicht nachgeschlagen)."):
        (
            "With only N · P_Rd in the [Beton:sg], the [Baustahl:sg] does not carry N_Ed: the "
            "[Normalkraft:sg] would already have to be in the [Beton:sg] at the point of zero "
            "[Moment:sg], and the tool does not calculate that (by default, not looked up)."),
    "ausserhalb der Profile": "outside the [Profil:pl]",
    "in den Profilen": "in the [Profil:pl]",
    "in der Kammer": "in the chamber",
    "der Abstand a der Last vom Auflager": "the distance a of the [Last:sg] from the [Auflager:sg]",
    "der Beiwert k": "the coefficient k",
    "der Beiwert m": "the coefficient m",
    "die Spannweite L": "the [Spannweite:sg] L",
    "ganz einbetoniert": "fully encased",
    "kammerbetoniert": "partially encased",
    "mit Beton gefüllt": "filled with [Beton:sg]",
    "{art}, um die schwache Achse": "{art}, about the weak [Achse:sg]",
    "{art}, um die starke Achse": "{art}, about the strong [Achse:sg]",
    "{art}, {rho} bis 3 %": "{art}, {rho} up to 3 %",
    "{art}, {rho} über 3 %": "{art}, {rho} above 3 %",
    (
        "δ = {delta:.2f} liegt nicht zwischen {ab:g} und {bis:g}: als Stahlbetonstütze nachweisen "
        "(5.3.1.2)."):
        (
            "δ = {delta:.2f} is not between {ab:g} and {bis:g}: verify as a reinforced [Beton:sg] "
            "[Stütze:sg] (5.3.1.2)."),
    (
        "δ = {delta:.2f} liegt nicht zwischen {ab:g} und {bis:g}: als Stahlstütze nachweisen "
        "(5.3.1.2)."):
        (
            "δ = {delta:.2f} is not between {ab:g} and {bis:g}: verify as a steel [Stütze:sg] "
            "(5.3.1.2)."),
    "(15) um {achse}": "(15) about {achse}",
    "(24) um {achse}: N_Ed erreicht N_cr,eff": "(24) about {achse}: N_Ed reaches N_cr,eff",
    "(25) um {achse}": "(25) about {achse}",
    "h/b = {h:.0f}/{b:.0f} = {hb:.2f} liegt nicht zwischen {ab:g} und {bis:g} (5.3.2.3).":
        "h/b = {h:.0f}/{b:.0f} = {hb:.2f} is not between {ab:g} and {bis:g} (5.3.2.3).",
    "voll angenommen": "assumed full",
}
