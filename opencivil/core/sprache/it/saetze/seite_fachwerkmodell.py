# Die Sätze aus web/js/fachwerkmodell*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angehalten nach Runde {nr}: {was}.": "Fermato dopo il ciclo {nr}: {was}.",
    "Angehalten nach Schritt {nr}: {was}.": "Fermato dopo il passo {nr}: {was}.",
    "Anhalten": "Ferma",
    "Die Suche brach ab: {fehler}": "La ricerca si è interrotta: {fehler}",
    "Ergebnis": "[Ergebnis:Sg]",
    "Erst, wenn das Modell vollständig ist – was fehlt, steht unter der Zeichnung":
        "Solo quando [Fachwerkmodell:il] è completo – ciò che manca figura sotto [Zeichnung:il]",
    "Es sucht schon ein anderes Fachwerkmodell": "Un altro [Fachwerkmodell:sg] sta già cercando",
    "Fachwerk suchen": "Cerca [Fachwerk:sg]",
    "Fertig nach {n} {n:Runde|Runden}: kein Fachwerk trägt die Lasten.":
        "Terminato dopo {n} {n:ciclo|cicli}: [Fachwerk:nessun] porta [Last:i].",
    "Fertig nach {n} {n:Schritt|Schritten}: kein Fachwerk trägt die Lasten.":
        "Terminato dopo {n} {n:passo|passi}: [Fachwerk:nessun] porta [Last:i].",
    "Gefunden nach {n} {n:Runde|Runden}: {was}.": "Trovato dopo {n} {n:ciclo|cicli}: {was}.",
    "Gefunden nach {n} {n:Schritt|Schritten}: {was}.": "Trovato dopo {n} {n:passo|passi}: {was}.",
    (
        "Knoten in einem Raster über der Scheibe, dazu die Punkte der Lager und Lasten und die "
        "Ecken – je zwei Knoten ein möglicher Stab, wenn er ganz im Material liegt"):
        (
            "[Knoten:Pl] su una griglia sopra [Scheibe:il], più i punti [Auflager:dei] e "
            "[Last:dei] e [Ecke:i] – ogni coppia di [Knoten:pl] forma [Stab:un] possibile se giace"
            " interamente [Material:nel]"),
    "Live": "In diretta",
    "Modell unfertig": "[Fachwerkmodell:Sg] incompleto",
    "Nach diesem Schritt anhalten – das Fachwerk wird aus der Form gelesen, wie sie ist":
        "Fermare dopo questo passo – [Fachwerk:il] viene ricavata dalla forma così com’è",
    "Nach dieser Runde anhalten – ihr Fachwerk wird übernommen":
        "Fermare dopo questo ciclo – la sua [Fachwerk:sg] viene adottata",
    "Noch keine Scheibe.": "Ancora [Scheibe:nessun].",
    "Optimierung": "Ottimizzazione",
    "Ort [m]": "Posizione [m]",
    "Runde 1: Raster und mögliche Stäbe werden gelegt …":
        "Ciclo 1: vengono disposte la griglia e [Stab:i] possibili …",
    "Runde {nr}: {im_modell} von {moeglich} möglichen Stäben im Modell – {was}.":
        "Ciclo {nr}: {im_modell} di {moeglich} [Stab:pl] possibili considerate – {was}.",
    (
        "Runde {nr}: {im_modell} von {moeglich} möglichen Stäben im Modell, {dazu} kommen dazu – "
        "{was}."):
        (
            "Ciclo {nr}: {im_modell} di {moeglich} [Stab:pl] possibili considerate, {dazu} si "
            "aggiungono – {was}."),
    "Schritt 1: das Netz wird gelegt …": "Passo 1: la maglia viene disposta …",
    "Schritt {nr}: angehalten – das Fachwerk wird aus der Form gelesen …":
        "Passo {nr}: fermato – [Fachwerk:il] viene ricavata dalla forma …",
    (
        "Schritt {nr}: {elemente} Elemente, die Dichten ändern sich noch um bis zu {aenderung} – "
        "fertig unter {genug}."):
        (
            "Passo {nr}: {elemente} elementi, le densità variano ancora fino a {aenderung} – "
            "finito sotto {genug}."),
    "Sucht Runde um Runde, bis keine Stäbe mehr dazukommen":
        "Cerca ciclo dopo ciclo finché non si aggiungono più [Stab:pl]",
    "Verteilt das Material Schritt um Schritt zur steifsten Form und liest aus ihr das Fachwerk":
        (
            "Distribuisce [Material:il] passo dopo passo nella forma più rigida e ne ricava "
            "[Fachwerk:il]"),
    "Wie das Fachwerk gesucht wird": "Come viene cercata [Fachwerk:il]",
    "Zeichnen im Fenster mit «Scheibe».": "Disegnare nella finestra con «[Scheibe:Sg]».",
    "Zug": "Trazione",
    "Zug nur waagrecht und senkrecht": "Trazione solo orizzontale e verticale",
    "Zug rot, Druck blau und gestrichelt, die Form grau darunter":
        "Trazione in rosso, compressione in blu e tratteggiata, la forma in grigio sotto",
    (
        "Zug rot, Druck blau und gestrichelt; zwei Stäbe in einer Flucht durch einen Knoten ohne "
        "Last und Lager werden einer"):
        (
            "Trazione in rosso, compressione in blu e tratteggiata; due [Stab:pl] allineate "
            "attraverso [Knoten:un] senza [Last:sg] né [Auflager:sg] diventano una"),
    (
        "an einem Knoten, am Rand oder innen: fest in x und y, nur in x oder nur in y – zusammen "
        "halten sie die Scheibe, so dass sie sich weder verschieben noch drehen kann"):
        (
            "a [Knoten:un], [Rand:sul] o all’interno: fisso in x e y, solo in x o solo in y – "
            "insieme trattengono [Scheibe:il] in modo che non possa né spostarsi né ruotare"),
    "bis [m]": "a [m]",
    (
        "die Scheibe in Quadrate der Netzweite geteilt, jedes mit einer Dichte zwischen 0 und 1 – "
        "Schritt um Schritt verteilt sich der Anteil Material zur steifsten Form"):
        (
            "[Scheibe:il] divisa in quadrati della dimensione della maglia, ciascuno con una "
            "densità tra 0 e 1 – passo dopo passo la quota [Material:del] si distribuisce nella "
            "forma più rigida"),
    "ein Umriss aus Ecken – liegen mehrere da, ist Material, wo eine von ihnen ist":
        (
            "un contorno fatto di [Ecke:pl] – se ce ne sono più, c’è [Material:sg] dove si trova "
            "una di esse"),
    "eine Punktlast an einem Knoten, in jeder Richtung: F_h nach rechts, F_v nach unten positiv":
        (
            "[Einzellast:un] a [Knoten:un], in ogni direzione: F_h verso destra, F_v verso il "
            "basso positivi"),
    "gibt es nur bei der Ground Structure: die Form kennt keine Richtung des Zugs":
        "esiste solo per la Ground Structure: la forma non conosce una direzione della trazione",
    "hält an …": "arresto in corso …",
    "hält {wie}": "trattiene {wie}",
    "in seinem Innern ist kein Material, auf seinem Rand schon":
        "al suo interno non c’è [Material:sg], sul suo [Rand:sg] sì",
    (
        "ja: geneigte Stäbe tragen nur Druck, den Zug nehmen waagrechte und senkrechte auf – wie "
        "eine Bewehrung in x und y; geht so kein Fachwerk auf, sagt es die Meldung an der Last"):
        (
            "sì: [Stab:i] inclinate portano solo compressione, quelle orizzontali e verticali "
            "assorbono la trazione – come [Bewehrung:un] in x e y; se in questo modo "
            "[Fachwerk:nessun] funziona, lo dice il messaggio [Last:al]"),
    "kein Stab trägt": "[Stab:nessun] porta",
    (
        "keines und keine Dicke: ohne Bemessung hängen Fachwerk und Kräfte nur von Form, Lagern "
        "und Lasten ab"):
        (
            "nessuno e nessuno spessore: senza [Bemessung:sg] [Fachwerk:il] e le forze dipendono "
            "solo da forma, [Auflager:pl] e [Last:pl]"),
    (
        "nach jedem Schritt zeigt das Bild rechts die Form – «Anhalten» liest das Fachwerk aus "
        "ihr, so wie sie ist"):
        (
            "dopo ogni passo l’immagine a destra mostra la forma – «Ferma» ricava [Fachwerk:il] "
            "dalla forma così com’è"),
    (
        "nach jeder Runde zeigt das Bild rechts das Fachwerk dieser Runde – «Anhalten» übernimmt "
        "es, so wie es ist"):
        (
            "dopo ogni ciclo l’immagine a destra mostra [Fachwerk:il] di quel ciclo – «Ferma» la "
            "adotta così com’è"),
    "neu zu suchen": "da cercare di nuovo",
    "noch nicht gesucht": "non ancora cercata",
    "sucht, Runde {nr}": "ricerca, ciclo {nr}",
    "sucht, Schritt {nr}": "ricerca, passo {nr}",
    "von [m]": "da [m]",
    (
        "wählt unter den Fachwerken im Gleichgewicht das mit dem kleinsten V; Runde um Runde "
        "kommen die Stäbe dazu, die V noch senken"):
        (
            "sceglie tra [Fachwerk:i] in [Gleichgewicht:sg] quella con il V minore; ciclo dopo "
            "ciclo si aggiungono [Stab:i] che abbassano ancora V"),
    "x nach rechts, y nach oben, in m; Lasten in kN":
        "x verso destra, y verso l’alto, in m; [Last:pl] in kN",
    "{n} {n:Stab|Stäbe}, V = {v} kNm": "{n} {n:[Stab:sg]|[Stab:pl]}, V = {v} kNm",
    "«{name}» gibt es nur bei der Ground Structure – die Form kennt keine Richtung des Zugs.":
        (
            "«{name}» esiste solo per la Ground Structure – la forma non conosce una direzione "
            "della trazione."),
    (
        "aus den Mittellinien der Form gelesen: Knoten, wo eine Linie endet, sich verzweigt oder "
        "knickt, an Lagern und Lasten und an den Ecken – die Kräfte wählt dieselbe Optimierung wie"
        " bei der Ground Structure"):
        (
            "ricavata dalle linee mediane della forma: [Knoten:pl] dove una linea finisce, si "
            "dirama o piega, [Auflager:ai], [Last:ai] e ai vertici – le forze sono scelte dalla "
            "stessa ottimizzazione della Ground Structure"),
}
