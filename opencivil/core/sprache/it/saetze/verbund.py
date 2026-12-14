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
}
