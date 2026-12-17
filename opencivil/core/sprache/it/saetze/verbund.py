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
    (
        "Je Lastfall tragen die Dübel bis zum Momentennullpunkt N · P_Rd: das Werkzeug prüft den "
        "Verdübelungsgrad (29) und rechnet, wo die Dübel nicht reichen, mit Teilverdübelung "
        "(6.1.1.6)."):
        (
            "Per ogni [Lastfall:sg] [Dübel:i] fino al punto di [Moment:sg] nullo portano N · P_Rd:"
            " lo strumento controlla il grado di [Verdübelung:sg] (29) e, dove [Dübel:i] non "
            "bastano, calcola con [Verdübelung:sg] parziale (6.1.1.6)."),
    (
        "Stahl und Beton tragen zusammen, ohne Schlupf, wie 5.1.2.1 es annimmt – ob Dübel dafür "
        "reichen, prüft das Werkzeug nicht."):
        (
            "Acciaio e [Beton:sg] lavorano insieme, senza [Gleiten:sg], come assume 5.1.2.1 – lo "
            "strumento non controlla se [Dübel:i] bastano a tal fine."),
    (
        "Tabelle 7 kennt diesen Querschnitt nicht. Als Verbundstütze rechnet das Werkzeug ein "
        "einziges I-Profil oder Rohr aus der Profiltabelle: ganz einbetoniert, nur zwischen den "
        "Flanschen betoniert oder als Rohr mit Beton gefüllt, ohne Beton daneben."):
        (
            "La tabella 7 non prevede questa [Querschnitt:sg]. Come [Verbundstütze:sg] lo "
            "strumento calcola un solo [Profil:sg] a I o [Rohr:sg] della tabella dei [Profil:pl]: "
            "completamente rivestito, gettato solo tra [Flansch:i] o come [Rohr:sg] riempito di "
            "[Beton:sg], senza [Beton:sg] accanto."),
    (
        "x_p/h liegt über 0.4, wo Figur 1 endet: dort rechnet das Werkzeug den Biegewiderstand "
        "nicht (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "x_p/h supera 0.4, dove termina la figura 1: lì lo strumento non calcola "
            "[Biegewiderstand:il] (per impostazione, non verificato [Norm:nel])."),
    (
        "{zeichen} = {wert:.1f} über {grenze:.1f} nach Tabelle 6: das lokale Beulen rechnet das "
        "Werkzeug bei Verbundstützen nicht (5.3.1.6)."):
        (
            "{zeichen} = {wert:.1f} oltre {grenze:.1f} secondo la tabella 6: lo strumento non "
            "calcola [Beulen:il] locale per [Verbundstütze:i] (5.3.1.6)."),
    "{angaben} {n:fehlt|fehlen}": "{angaben} {n:manca|mancano}",
    (
        "Das Rohr «{name}» ist innen leer. Als Verbundstütze rechnet ein gefülltes Rohr: Beton "
        "ganz in seinem Loch und keiner daneben."):
        (
            "[Rohr:Il] «{name}» è vuoto all’interno. Come [Verbundstütze:sg] si calcola [Rohr:un] "
            "riempito: [Beton:sg] interamente nel suo vuoto e nessuno accanto."),
    (
        "Doppelsymmetrisch muss die Stütze sein (5.3.2.1): der Schwerpunkt von «{name}» liegt "
        "{versatz:.1f} mm neben der Mitte des Profils."):
        (
            "[Stütze:Il] deve essere doppiamente simmetrico (5.3.2.1): [Schwerpunkt:il] di "
            "«{name}» si trova a {versatz:.1f} mm dal centro [Profil:del]."),
    (
        "Doppelsymmetrisch muss die Stütze sein (5.3.2.1): «{name}» liegt nicht symmetrisch zu y "
        "und z, I_yz ist nicht null."):
        (
            "[Stütze:Il] deve essere doppiamente simmetrico (5.3.2.1): «{name}» non è simmetrico "
            "rispetto a y e z, I_yz non è nullo."),
    (
        "Ein Blech liegt über Klasse 2: plastisch darf der Verbundquerschnitt so nicht rechnen, "
        "und elastisch nach 5.1.2.4 und 5.1.2.5 rechnet ihn das Werkzeug noch nicht."):
        (
            "[Blech:Un] supera la [Sorte:sg] 2: [Querschnitt:il] mista non può allora essere "
            "calcolata plasticamente, e lo strumento non la calcola ancora elasticamente secondo "
            "5.1.2.4 e 5.1.2.5."),
    (
        "Gezogener Betonstahl {liste} ist nicht in der Duktilitätsklasse B oder C: plastisch darf "
        "der Verbundquerschnitt so nicht rechnen (5.1.2.3), und elastisch rechnet ihn das Werkzeug"
        " noch nicht."):
        (
            "[Betonstahl:Sg] teso {liste} non è nella [Sorte:sg] di [Duktilität:sg] B o C: "
            "[Querschnitt:il] mista non può allora essere calcolata plasticamente (5.1.2.3), e lo "
            "strumento non la calcola ancora elasticamente."),
    (
        "Mit nur N · P_Rd im Beton trägt der Baustahl N_Ed nicht: die Normalkraft müsste schon am "
        "Momentennullpunkt im Beton stecken, und das rechnet das Werkzeug nicht (nach Vorgabe, "
        "nicht nachgeschlagen)."):
        (
            "Con solo N · P_Rd [Beton:nel], [Baustahl:il] non porta N_Ed: [Normalkraft:il] "
            "dovrebbe trovarsi già [Beton:nel] al punto di [Moment:sg] nullo, e lo strumento non "
            "lo calcola (per impostazione, non verificato [Norm:nel])."),
    "ausserhalb der Profile": "fuori [Profil:dai]",
    "in den Profilen": "[Profil:nei]",
    "in der Kammer": "nella camera",
    "der Abstand a der Last vom Auflager": "la distanza a [Last:del] dall’[Auflager:sg]",
    "der Beiwert k": "il coefficiente k",
    "der Beiwert m": "il coefficiente m",
    "die Spannweite L": "[Spannweite:il] L",
    "ganz einbetoniert": "completamente rivestito",
    "kammerbetoniert": "parzialmente rivestito",
    "mit Beton gefüllt": "riempito di [Beton:sg]",
    "{art}, um die schwache Achse": "{art}, attorno [Achse:al] debole",
    "{art}, um die starke Achse": "{art}, attorno [Achse:al] forte",
    "{art}, {rho} bis 3 %": "{art}, {rho} fino al 3 %",
    "{art}, {rho} über 3 %": "{art}, {rho} oltre il 3 %",
    (
        "δ = {delta:.2f} liegt nicht zwischen {ab:g} und {bis:g}: als Stahlbetonstütze nachweisen "
        "(5.3.1.2)."):
        (
            "δ = {delta:.2f} non è compreso tra {ab:g} e {bis:g}: verificare come [Stütze:sg] in "
            "[Beton:sg] armato (5.3.1.2)."),
    (
        "δ = {delta:.2f} liegt nicht zwischen {ab:g} und {bis:g}: als Stahlstütze nachweisen "
        "(5.3.1.2)."):
        (
            "δ = {delta:.2f} non è compreso tra {ab:g} e {bis:g}: verificare come [Stütze:sg] in "
            "acciaio (5.3.1.2)."),
    "(15) um {achse}": "(15) attorno a {achse}",
    "(24) um {achse}: N_Ed erreicht N_cr,eff": "(24) attorno a {achse}: N_Ed raggiunge N_cr,eff",
    "(25) um {achse}": "(25) attorno a {achse}",
    "h/b = {h:.0f}/{b:.0f} = {hb:.2f} liegt nicht zwischen {ab:g} und {bis:g} (5.3.2.3).":
        "h/b = {h:.0f}/{b:.0f} = {hb:.2f} non è compreso tra {ab:g} e {bis:g} (5.3.2.3).",
    "voll angenommen": "ipotizzato completo",
}
