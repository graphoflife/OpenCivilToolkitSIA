# Die Sätze aus opencivil/stabwerk/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Stegdicke": "Spessore [Steg:del]",
    "Abstand des Schwerpunkts vom oberen Rand": "Distanza [Schwerpunkt:del] [Rand:dal] superiore",
    "Anfang": "Inizio",
    "Aussendurchmesser": "Diametro esterno",
    "Bei Linienlagern und Bettung steht die Summe; ihr Moment um den Ursprung.":
        (
            "Per [Auflager:i] lineari e [Bettung:il] è indicata la somma; il suo [Moment:sg] "
            "rispetto all’origine."),
    "Biegesteifigkeit um y": "[Biegesteifigkeit:Sg] attorno a y",
    "Biegesteifigkeit um z": "[Biegesteifigkeit:Sg] attorno a z",
    "Dehnsteifigkeit": "[Steifigkeit:Sg] assiale",
    (
        "Der Querschnitt ist vom Anfang des Stabs her gesehen, seine Unterseite auf der "
        "gestrichelten Faser: N, V_z, M_y und T sind die des Systems, M_z und V_y haben das andere"
        " Vorzeichen (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Querschnitt:Il] è osservata dall’inizio [Stab:del], con il lato inferiore sulla "
            "fibra tratteggiata: N, V_z, M_y e T sono quelli del sistema, M_z e V_y hanno il segno"
            " opposto (per impostazione, non verificato [Norm:nel])."),
    "Dichte": "Massa volumica",
    (
        "Die Achse des Stabs liegt im Schwerpunkt des Querschnitts, y_S = {e_g_y_s_formatiert_mm} "
        "mm und z_S = {e_g_z_s_formatiert_mm} mm: dort wirken die Schnittgrössen des Systems wie "
        "jeder Lastfall der Analyse."):
        (
            "[Achse:Il] [Stab:del] passa per [Schwerpunkt:il] [Querschnitt:del], y_S = "
            "{e_g_y_s_formatiert_mm} mm e z_S = {e_g_z_s_formatiert_mm} mm: lì agiscono "
            "[Schnittgrösse:i] del sistema, come ogni [Lastfall:sg] dell’analisi."),
    "Eigengewicht je Meter, {name}, {m.name}": "[Eigengewicht:Sg] per metro, {name}, {m.name}",
    "Einzellast": "[Einzellast:Sg]",
    "Einzelmoment": "[Moment:Sg] concentrato",
    "Feder {halt_feder_faktor:g} {einheit}": "Molla {halt_feder_faktor:g} {einheit}",
    "Flächenträgheitsmoment": "[Trägheitsmoment:Sg]",
    "Flächenträgheitsmoment um y": "[Trägheitsmoment:Sg] attorno a y",
    "Flächenträgheitsmoment um z": "[Trägheitsmoment:Sg] attorno a z",
    "Gelenk": "[Gelenk:Sg]",
    "Kreises": "cerchio",
    "Kreisring": "Corona circolare",
    "Kürzere": "più corto",
    "Linienmoment": "[Moment:Sg] lineare",
    "Längere": "più lungo",
    "Querschnitt «{name}»: kein E_eq – {befund.grund}":
        "[Querschnitt:Sg] «{name}»: nessun E_eq – {befund.grund}",
    "Querschnitt «{q.name}»: {q.fehler}": "[Querschnitt:Sg] «{q.name}»: {q.fehler}",
    "Querschnittsfläche": "Area [Querschnitt:del]",
    "Rechteckrohr": "[Rohr:Sg] rettangolare",
    "Rechtecks": "rettangolo",
    "Schubmodul": "Modulo di [Schub:sg]",
    "Steifigkeitsmatrix {teilname_e_t}, L = {t.L:.3f} m (kN, m)":
        "Matrice di [Steifigkeit:sg] {teilname_e_t}, L = {t.L:.3f} m (kN, m)",
    "Torsionssteifigkeit": "[Steifigkeit:Sg] torsionale",
    "Verdrehung nicht bestimmbar, da keine Steifigkeit":
        "[Verdrehung:Sg] non determinabile, in assenza di [Steifigkeit:sg]",
    "grösst": "più grande",
    "längs zum Stab": "lungo [Stab:il]",
    "massgebend für": "determinante per",
    "quer zum Stab": "trasversale [Stab:al]",
    "quer, in y des Stabs": "trasversale, in y [Stab:del]",
    "quer, in z des Stabs": "trasversale, in z [Stab:del]",
    "{stab}: Bettung, Summe": "{stab}: [Bettung:sg], somma",
    "{stab}: Lasten geradewegs ins Linienlager":
        "{stab}: [Last:pl] direttamente [Auflager:nel] lineare",
    (
        "{wer}: y und z sind keine Hauptachsen – |I_yz| = {_traegheit_abs_i_yz} ist {anteil} von "
        "min(I_y; I_z) = {_traegheit_kleiner}. Gerechnet wird ohne I_yz; in Wirklichkeit krümmt "
        "ein Moment um die steifere Achse {was} auch um die andere, um {anteil} davon. {folge}"):
        (
            "{wer}: y e z non sono [Achse:pl] principali – |I_yz| = {_traegheit_abs_i_yz} è il "
            "{anteil} di min(I_y; I_z) = {_traegheit_kleiner}. Si trascura I_yz; in realtà "
            "[Moment:un] attorno [Achse:al] più rigido {was} produce anche [Krümmung:un] attorno "
            "all’altro, nella misura del {anteil}. {folge}"),
    "{wort} Seite{wo}": "Lato {wort}{wo}",
    (
        "Aus dem Balkensystem «{self.system}»: {self.wahl}, {aufgezaehlt_self_staebe}. Je "
        "Kombination über diese Stäbe zusammen die Stellen mit {regel} – was überall null ist, "
        "gibt keine –, je mit den übrigen Schnittgrössen an derselben Stelle. Jede ist ein "
        "Lastfall der Nachweise. Wo etwas springt, sagt ihr Name die Seite – links zum Anfang des "
        "Stabs hin, rechts zu seinem Ende –, und hat eine Grösse dort ihren Extremwert auf beiden "
        "Seiten, zählen beide."):
        (
            "[Balkensystem:Dal] «{self.system}»: {self.wahl}, {aufgezaehlt_self_staebe}. Per ogni "
            "combinazione, su queste [Stab:pl] insieme, i punti con {regel} – ciò che è nullo "
            "ovunque non ne dà nessuno –, ciascuno con le altre [Schnittgrösse:pl] nello stesso "
            "punto. Ognuno è [Lastfall:un] [Nachweis:dei]. Dove qualcosa salta, il suo nome indica"
            " il lato – sinistra verso l’inizio [Stab:del], destra verso la sua fine –, e se una "
            "grandezza ha lì il suo valore estremo su entrambi i lati, contano entrambi."),
    (
        "Das System ist beweglich – die Steifigkeitsmatrix ist singulär und lässt sich nicht "
        "invertieren. Ohne Widerstand bewegen sich: {liste}. {rat}"):
        (
            "Il sistema è labile – la matrice di [Steifigkeit:sg] è singolare e non si può "
            "invertire. Si muovono senza [Widerstand:sg]: {liste}. {rat}"),
    "Es fehlt ein Lager, ein Stab oder ein Gelenk ist zu viel.":
        "Manca [Auflager:un], oppure c’è [Stab:un] o [Gelenk:un] di troppo.",
    "Querschnitt «{q.name}»": "[Querschnitt:Sg] «{q.name}»",
    (
        "Steifigkeit: E_cm des Betons, E_a des Baustahls oder das E eines eigenen Materials; bei "
        "einem Querschnitt aus Platte oder Querschnittsanalyse wahlweise sein E_eq bei N und M, "
        "eine Sekantensteifigkeit (SIA 262:2025, 4.1.4.1.2). Gerechnet am ungerissenen "
        "Querschnitt, wie die Norm es für die Analyse in der Regel vorsieht (4.1.4.1.3), aber ohne"
        " die Bewehrung und ohne Schubverformung. Gleichgewicht am unverformten System (Theorie 1."
        " Ordnung): das gilt, solange die Wirkungen 2. Ordnung klein bleiben (4.1.3.2.2). Schlanke"
        " Druckglieder sind nach 4.3.7 nachzuweisen; eine Schiefstellung nach 4.1.3.2.3, (17) "
        "lässt sich als waagrechte Last ansetzen."):
        (
            "[Steifigkeit:Sg]: E_cm [Beton:del], E_a [Baustahl:del] o l’E di un [Material:sg] "
            "proprio; per [Querschnitt:un] da [Platte:un] o da [Querschnittsanalyse:un], a scelta "
            "il suo E_eq con N e M, [Steifigkeit:un] secante (SIA 262:2025, 4.1.4.1.2). Calcolato "
            "[Querschnitt:sul] non fessurata, come [Norm:il] lo prevede di regola per l’analisi "
            "(4.1.4.1.3), ma senza [Bewehrung:il] e senza [Verformung:sg] a [Schub:sg]. "
            "[Gleichgewicht:Sg] sul sistema indeformato (teoria del 1° ordine): ciò vale finché "
            "gli effetti del 2° ordine restano piccoli (4.1.3.2.2). Gli elementi compressi snelli "
            "vanno verificati secondo 4.3.7; un’inclinazione secondo 4.1.3.2.3, (17) si può "
            "applicare come [Last:un] orizzontale."),
    "Verformungen und Schnittgrössen sind darum nur genähert.":
        "[Verformung:I] e [Schnittgrösse:i] sono quindi solo approssimate.",
}
