# Die Sätze aus opencivil/verbund/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    (
        "Die Knicklänge L_K,{achse} = {L_K:.2f} m ist länger als die Stütze, L = {fall.L:.2f} m: "
        "unverschieblich gehalten, wie (24) es verlangt, ist sie höchstens so lang (5.3.4.1). Die "
        "Länge der Stütze angeben."):
        (
            "[Knicklänge:Le] L_K,{achse} = {L_K:.2f} m dépasse la longueur de [Stütze:le], L = "
            "{fall.L:.2f} m : maintenue de façon indéplaçable, comme l’exige (24), elle n’est pas "
            "plus longue que celle-ci (5.3.4.1). Indiquer la longueur de [Stütze:le]."),
    "Einfeld": "[Feld:Sg] unique",
    "Einfeld auf zwei Auflagern: gerechnet wird mit der Spannweite L.":
        "[Feld:Sg] unique sur deux [Auflager:pl] : [Berechnung:le] utilise [Spannweite:le] L.",
    "Endfeld": "[Feld:Sg] de rive",
    "Endfeld einer durchlaufenden Decke: gerechnet wird mit 0.9 L.":
        "[Feld:Sg] de rive [Decke:du] continu : [Berechnung:le] utilise 0.9 L.",
    "Gleichmässig über die ganze Spannweite verteilt: die Schublänge ist L/4.":
        "Uniformément répartie sur toute [Spannweite:le] : [Spannweite:le] [Schub:de] vaut L/4.",
    "Innenfeld": "[Feld:Sg] intermédiaire",
    "Innenfeld einer durchlaufenden Decke: gerechnet wird mit 0.8 L.":
        "[Feld:Sg] intermédiaire [Decke:du] continu : [Berechnung:le] utilise 0.8 L.",
    (
        "Zwei gleiche Einzellasten, symmetrisch im Feld: die Schublänge ist ihr Abstand a vom "
        "nächsten Auflager."):
        (
            "Deux [Einzellast:pl] égales, symétriques dans [Feld:le] : [Spannweite:le] [Schub:de] "
            "est leur distance a [Auflager:au] le plus proche."),
    "gleichmässig": "uniforme",
    "zwei Einzellasten": "deux [Einzellast:pl]",
    (
        "λ̄_{k.achse} = {k.lam:.2f} liegt über {LAMBDA_BIS:g}: dort endet das vereinfachte "
        "Verfahren der Norm (5.3.2.1), ein anderes rechnet das Werkzeug nicht."):
        (
            "λ̄_{k.achse} = {k.lam:.2f} dépasse {LAMBDA_BIS:g} : [Verfahren:le] simplifiée "
            "[Norm:du] s’arrête là (5.3.2.1), et l’outil n’en calcule pas d’autre."),
    (
        "Je Lastfall tragen die Dübel bis zum Momentennullpunkt N · P_Rd: das Werkzeug prüft den "
        "Verdübelungsgrad (29) und rechnet, wo die Dübel nicht reichen, mit Teilverdübelung "
        "(6.1.1.6)."):
        (
            "Pour chaque [Lastfall:sg], [Dübel:les] jusqu’au point de [Moment:sg] nul reprennent N"
            " · P_Rd : l’outil vérifie le degré de [Verdübelung:sg] (29) et, là où [Dübel:les] ne "
            "suffisent pas, calcule avec [Verdübelung:un] partielle (6.1.1.6)."),
    (
        "Stahl und Beton tragen zusammen, ohne Schlupf, wie 5.1.2.1 es annimmt – ob Dübel dafür "
        "reichen, prüft das Werkzeug nicht."):
        (
            "L’acier et [Beton:le] travaillent ensemble, sans [Gleiten:sg], comme le suppose "
            "5.1.2.1 – l’outil ne vérifie pas si [Dübel:les] suffisent pour cela."),
    (
        "Tabelle 7 kennt diesen Querschnitt nicht. Als Verbundstütze rechnet das Werkzeug ein "
        "einziges I-Profil oder Rohr aus der Profiltabelle: ganz einbetoniert, nur zwischen den "
        "Flanschen betoniert oder als Rohr mit Beton gefüllt, ohne Beton daneben."):
        (
            "Le tableau 7 ne prévoit pas cette [Querschnitt:sg]. Comme [Verbundstütze:sg], l’outil"
            " calcule un seul [Profil:sg] en I ou [Rohr:sg] de la table des [Profil:pl] : "
            "entièrement enrobé, bétonné seulement entre [Flansch:les] ou en [Rohr:sg] rempli "
            "[Beton:de], sans [Beton:sg] à côté."),
    (
        "x_p/h liegt über 0.4, wo Figur 1 endet: dort rechnet das Werkzeug den Biegewiderstand "
        "nicht (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "x_p/h dépasse 0.4, où la figure 1 s’arrête : l’outil n’y calcule pas "
            "[Biegewiderstand:le] (par défaut, non vérifié dans [Norm:le])."),
    (
        "{zeichen} = {wert:.1f} über {grenze:.1f} nach Tabelle 6: das lokale Beulen rechnet das "
        "Werkzeug bei Verbundstützen nicht (5.3.1.6)."):
        (
            "{zeichen} = {wert:.1f} supérieur à {grenze:.1f} selon le tableau 6 : l’outil ne "
            "calcule pas [Beulen:le] local pour [Verbundstütze:les] (5.3.1.6)."),
    "{angaben} {n:fehlt|fehlen}": "{angaben} {n:manque|manquent}",
    (
        "Das Rohr «{name}» ist innen leer. Als Verbundstütze rechnet ein gefülltes Rohr: Beton "
        "ganz in seinem Loch und keiner daneben."):
        (
            "[Rohr:Le] « {name} » est vide à l’intérieur. Comme [Verbundstütze:sg], on calcule "
            "[Rohr:un] rempli : [Beton:sg] entièrement dans son trou et aucun à côté."),
    (
        "Doppelsymmetrisch muss die Stütze sein (5.3.2.1): der Schwerpunkt von «{name}» liegt "
        "{versatz:.1f} mm neben der Mitte des Profils."):
        (
            "[Stütze:Le] doit être doublement symétrique (5.3.2.1) : [Schwerpunkt:le] de "
            "« {name} » se trouve à {versatz:.1f} mm du centre [Profil:du]."),
    (
        "Doppelsymmetrisch muss die Stütze sein (5.3.2.1): «{name}» liegt nicht symmetrisch zu y "
        "und z, I_yz ist nicht null."):
        (
            "[Stütze:Le] doit être doublement symétrique (5.3.2.1) : « {name} » n’est pas "
            "symétrique selon y et z, I_yz n’est pas nul."),
    (
        "Ein Blech liegt über Klasse 2: plastisch darf der Verbundquerschnitt so nicht rechnen, "
        "und elastisch nach 5.1.2.4 und 5.1.2.5 rechnet ihn das Werkzeug noch nicht."):
        (
            "[Blech:Un] dépasse la [Sorte:sg] 2 : [Querschnitt:le] mixte ne peut alors pas être "
            "calculée plastiquement, et l’outil ne la calcule pas encore élastiquement selon "
            "5.1.2.4 et 5.1.2.5."),
    (
        "Gezogener Betonstahl {liste} ist nicht in der Duktilitätsklasse B oder C: plastisch darf "
        "der Verbundquerschnitt so nicht rechnen (5.1.2.3), und elastisch rechnet ihn das Werkzeug"
        " noch nicht."):
        (
            "[Betonstahl:Sg] tendu {liste} n’est pas en [Sorte:sg] de [Duktilität:sg] B ou C : "
            "[Querschnitt:le] mixte ne peut alors pas être calculée plastiquement (5.1.2.3), et "
            "l’outil ne la calcule pas encore élastiquement."),
    (
        "Mit nur N · P_Rd im Beton trägt der Baustahl N_Ed nicht: die Normalkraft müsste schon am "
        "Momentennullpunkt im Beton stecken, und das rechnet das Werkzeug nicht (nach Vorgabe, "
        "nicht nachgeschlagen)."):
        (
            "Avec seulement N · P_Rd dans [Beton:le], [Baustahl:le] ne reprend pas N_Ed : "
            "[Normalkraft:le] devrait déjà se trouver dans [Beton:le] au point de [Moment:sg] nul,"
            " et l’outil ne le calcule pas (par défaut, non vérifié dans [Norm:le])."),
    "ausserhalb der Profile": "hors [Profil:des]",
    "in den Profilen": "dans [Profil:les]",
    "in der Kammer": "dans la chambre",
    "der Abstand a der Last vom Auflager": "la distance a de [Last:le] à [Auflager:le]",
    "der Beiwert k": "le coefficient k",
    "der Beiwert m": "le coefficient m",
    "die Spannweite L": "[Spannweite:le] L",
    "ganz einbetoniert": "entièrement enrobé",
    "kammerbetoniert": "partiellement enrobé",
    "mit Beton gefüllt": "rempli de [Beton:sg]",
    "{art}, um die schwache Achse": "{art}, autour de [Achse:le] faible",
    "{art}, um die starke Achse": "{art}, autour de [Achse:le] fort",
    "{art}, {rho} bis 3 %": "{art}, {rho} jusqu’à 3 %",
    "{art}, {rho} über 3 %": "{art}, {rho} au-delà de 3 %",
    (
        "δ = {delta:.2f} liegt nicht zwischen {ab:g} und {bis:g}: als Stahlbetonstütze nachweisen "
        "(5.3.1.2)."):
        (
            "δ = {delta:.2f} n’est pas compris entre {ab:g} et {bis:g} : vérifier comme "
            "[Stütze:sg] en [Beton:sg] armé (5.3.1.2)."),
    (
        "δ = {delta:.2f} liegt nicht zwischen {ab:g} und {bis:g}: als Stahlstütze nachweisen "
        "(5.3.1.2)."):
        (
            "δ = {delta:.2f} n’est pas compris entre {ab:g} et {bis:g} : vérifier comme "
            "[Stütze:sg] en acier (5.3.1.2)."),
    "(15) um {achse}": "(15) autour de {achse}",
    "(25) um {achse}": "(25) autour de {achse}",
    "h/b = {h:.0f}/{b:.0f} = {hb:.2f} liegt nicht zwischen {ab:g} und {bis:g} (5.3.2.3).":
        "h/b = {h:.0f}/{b:.0f} = {hb:.2f} n’est pas compris entre {ab:g} et {bis:g} (5.3.2.3).",
    "(24) um {achse}: N_Ed erreicht N_cr,eff": "(24) autour de {achse} : N_Ed atteint N_cr,eff",
    "voll angenommen": "supposé complet",
}
