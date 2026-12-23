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
    "Linienmoment": "[Moment:Sg] lineare",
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
    "({i}, {j}) liegt ausserhalb des Profils (Zeile {i} beginnt bei {m}).":
        "({i}, {j}) è fuori dal profilo a skyline (la riga {i} inizia a {m}).",
    "Alle Stäbe sind dort gelenkig angeschlossen; die Drehung ist gestrichen und null gesetzt.":
        "Tutte [Stab:i] vi sono incernierate; [Verdrehung:il] è eliminata e posta a zero.",
    "Arbeitsgleiche Knotenkräfte der Lasten auf einem Stab":
        "Forze nodali equivalenti in lavoro [Last:dei] su [Stab:un]",
    "Arbeitsgleiche Knotenkräfte der Lasten, je Ebene":
        "Forze nodali equivalenti in lavoro [Last:dei], per ciascuna direzione",
    "Aus dem Balkensystem kommt kein Lastfall.":
        "[Balkensystem:Il] non fornisce [Lastfall:nessun].",
    "Bettung eines Stabs, je Ebene quer und längs":
        "[Bettung:Sg] di [Stab:un], per ciascuna direzione, trasversale e longitudinale",
    "Bettung eines Stabs, quer und längs": "[Bettung:Sg] di [Stab:un], trasversale e longitudinale",
    "Bettung {feder:g} {einheit}": "[Bettung:Sg] {feder:g} {einheit}",
    "Biegelinie und Längsverschiebung": "Linea elastica e [Verschiebung:sg] longitudinale",
    "Biegelinien, Längsverschiebung und Verdrillung":
        "Linee elastiche, [Verschiebung:sg] longitudinale e [Verdrehung:sg] di [Torsion:sg]",
    (
        "Dabei verschiebt sich nichts: Stäbe drehen sich um ihre Achse, und nichts hält sie "
        "dagegen. Das behebt ein Lager, das diese Drehung festhält – oder ein Gelenk an beiden "
        "Enden: dann trägt der Stab keine Torsion."):
        (
            "Nulla si sposta: delle [Stab:pl] ruotano attorno al proprio [Achse:sg] e nulla le "
            "trattiene. Vi rimedia [Lager:un] che blocca questa [Verdrehung:sg] – oppure "
            "[Gelenk:un] a entrambe le estremità: allora [Stab:il] non porta [Torsion:nessun]."),
    "Dehn- und Biegesteifigkeit müssen grösser als null sein.":
        "[Steifigkeit:I] assiale e flessionale devono essere maggiori di zero.",
    "Dehn-, Biege- und Torsionssteifigkeit müssen grösser als null sein.":
        "[Steifigkeit:I] assiale, flessionale e torsionale devono essere maggiori di zero.",
    (
        "Der Drehwinkel β dreht y und z des Stabs im Rechtssinn um seine x-Achse. Bei einem "
        "lotrechten Stab ist y vor der Drehung die Achse −Y des Systems."):
        (
            "L’angolo β ruota y e z [Stab:del] in senso orario attorno al suo [Achse:sg] x. Per "
            "[Stab:un] verticale, y è, prima [Verdrehung:del], [Achse:il] −Y del sistema."),
    "Der Steg t_w ist breiter als der Flansch b.": "[Steg:Il] t_w è più larga [Flansch:del] b.",
    "Die Flansche sind zusammen dicker als die Höhe h.":
        "Insieme, [Flansch:i] sono più spesse dell’altezza h.",
    "Die Wand t ist zu dick: 2·t muss kleiner als D sein.":
        "Lo spessore t è troppo grande: 2·t deve essere minore di D.",
    "Die Wand t ist zu dick: 2·t muss kleiner als b und h sein.":
        "Lo spessore t è troppo grande: 2·t deve essere minore di b e di h.",
    "Die massgebenden Stellen": "I punti determinanti",
    "Die rechte Seite hat {len_f} statt {n} Zahlen.":
        "Il termine noto ha {len_f} numeri invece di {n}.",
    "Eigengewicht, «{name}» aus {m.name}": "[Eigengewicht:Sg], «{name}» in {m.name}",
    "Ein Block braucht verschiedene Unbekannte.": "Un blocco richiede incognite distinte.",
    (
        "Ein Gelenk gibt dem Stabende eine eigene Drehung als Unbekannte; der Knoten dreht sich "
        "unabhängig davon."):
        (
            "[Gelenk:Un] dà all’estremità [Stab:del] una propria [Verdrehung:sg] come incognita; "
            "[Knoten:il] ruota indipendentemente."),
    (
        "Ein Gelenk löst am Stabende alle drei Momente, wie ein Kugelgelenk (nach Vorgabe, nicht "
        "nachgeschlagen): das Stabende bekommt eigene Drehungen als Unbekannte. Mit Gelenken an "
        "beiden Enden trägt ein Stab keine Torsion."):
        (
            "[Gelenk:Un] svincola tutti e tre [Moment:i] all’estremità [Stab:del], come uno snodo "
            "sferico (per impostazione, non verificato [Norm:nel]): l’estremità [Stab:del] riceve "
            "proprie [Verdrehung:pl] come incognite. Con [Gelenk:pl] a entrambe le estremità, "
            "[Stab:un] non porta [Torsion:nessun]."),
    "Ein Stab im Raum: drei ebene Stäbe": "[Stab:Un] nello spazio: tre [Stab:pl] piane",
    "Eine Last im Fall «{fall.name}» liegt auf «{last.stab}», den es nicht gibt.":
        "[Last:Un] nel caso «{fall.name}» si trova su «{last.stab}», che non esiste.",
    "Eine Vorlage «{schluessel}» gibt es nicht. Möglich sind: {moeglich}.":
        "Non esiste [Vorlage:nessun] «{schluessel}». Possibili: {moeglich}.",
    "Extremwerte": "Valori estremi",
    "Gesamtsteifigkeitsmatrix (kN, m)": "Matrice di [Steifigkeit:sg] globale (kN, m)",
    "Gesamtsteifigkeitsmatrix und Gleichungssystem":
        "Matrice di [Steifigkeit:sg] globale e sistema di equazioni",
    "Gleichgewichtsprobe (Moment um den Ursprung)":
        "Controllo dell’[Gleichgewicht:sg] ([Moment:sg] rispetto all’origine)",
    "Je Zeile eine erste Spalte.": "Una prima colonna per riga.",
    (
        "Kein Stab – es gibt nichts zu rechnen. Eine Linie wird zum Stab, sobald sie Querschnitt "
        "und Material hat."):
        (
            "[Stab:Nessun] – non c’è nulla da calcolare. Una linea diventa [Stab:un] appena ha "
            "[Querschnitt:un] e [Material:un]."),
    "Keine Beiwerte – die Kombination ist leer.": "Nessun coefficiente – la combinazione è vuota.",
    (
        "Knotenlast am Knoten {last.knoten} (Fall «{fall.name}»): dort ist kein Stab, der sie "
        "aufnimmt."):
        (
            "[Last:Sg] nodale [Knoten:nel] {last.knoten} (caso «{fall.name}»): lì non c’è "
            "[Stab:nessun] che lo riprenda."),
    "Kürzere Seite": "Lato più corto",
    "Kürzere Seite des Flanschs": "Lato più corto [Flansch:del]",
    "Kürzere Seite des Stegs": "Lato più corto [Steg:del]",
    "Kürzere Seite eines Flanschs": "Lato più corto di [Flansch:un]",
    "Lagerkräfte, auf das Tragwerk": "[Auflagerkraft:Pl], agenti [Tragwerk:sul]",
    "Lastvektor (kN, kNm) und Lösung (m, rad)":
        "Vettore dei [Last:pl] (kN, kNm) e soluzione (m, rad)",
    "Längere Seite": "Lato più lungo",
    "Längere Seite des Flanschs": "Lato più lungo [Flansch:del]",
    "Längere Seite des Stegs": "Lato più lungo [Steg:del]",
    "Längere Seite eines Flanschs": "Lato più lungo di [Flansch:un]",
    "Mittlere Breite": "Larghezza media",
    (
        "Moment am Knoten {last.knoten} (Fall «{fall.name}»): alle Stäbe sind dort gelenkig "
        "angeschlossen, nichts nimmt es auf."):
        (
            "[Moment:Sg] [Knoten:nel] {last.knoten} (caso «{fall.name}»): tutte [Stab:i] vi sono "
            "incernierate, nulla lo riprende."),
    "Schnittgrössen an den Stabenden": "[Schnittgrösse:Pl] alle estremità [Stab:dei]",
    "Schnittgrössen aus den Kräften an den Stabenden":
        "[Schnittgrösse:Pl] dalle forze alle estremità [Stab:del]",
    "Schnittgrössen in den Achsen des Stabs": "[Schnittgrösse:Pl] [Achse:nei] [Stab:del]",
    "Stabquerschnitte": "[Querschnitt:Pl] [Stab:dei]",
    (
        "Steifigkeit: E_cm und G_cm des Betons, E_a und G_a des Baustahls oder E und G eines "
        "eigenen Materials, am ungerissenen Querschnitt ohne Bewehrung und ohne Schubverformung. "
        "Bei einem Querschnitt aus einer Platte oder Querschnittsanalyse wahlweise sein E_eq bei N"
        " und M, eine Sekantensteifigkeit (SIA 262:2025, 4.1.4.1.2): es gilt für EA, EI_y und "
        "EI_z, die Torsion behält G_cm. y und z gelten als Hauptachsen des Querschnitts; das "
        "Deviationsmoment einer Querschnittsanalyse bleibt aussen vor, ab {kopplung:.0f} % von "
        "min(I_y; I_z) mit einem Hinweis (beides nach Vorgabe, nicht nachgeschlagen). Die Torsion "
        "nach St. Venant, ohne Wölbkrafttorsion und ohne den Abstand von Schubmittelpunkt und "
        "Schwerpunkt (nach Vorgabe, nicht nachgeschlagen). Beim Beton ungerissen auch die Torsion:"
        " Abminderungen für Risse und Kriechen lässt die Norm zu, sie können aber günstig oder "
        "ungünstig wirken (SIA 262:2025, 4.1.4.1.3). Gleichgewicht am unverformten System (Theorie"
        " 1. Ordnung): das gilt, solange die Wirkungen 2. Ordnung klein bleiben (4.1.3.2.2); "
        "Kippen und Knicken sind nachzuweisen."):
        (
            "[Steifigkeit:Sg]: E_cm e G_cm [Beton:del], E_a e G_a [Baustahl:del] o E e G di "
            "[Material:un] proprio, sulla [Querschnitt:sg] non fessurata senza [Bewehrung:sg] e "
            "senza [Verformung:sg] da [Schub:sg]. Per [Querschnitt:un] da [Platte:un] o da "
            "[Querschnittsanalyse:un], a scelta il suo E_eq con N e M, una [Steifigkeit:sg] "
            "secante (SIA 262:2025, 4.1.4.1.2): vale per EA, EI_y e EI_z, [Torsion:il] mantiene "
            "G_cm. y e z sono assunti come [Achse:pl] principali [Querschnitt:del]; [Moment:il] "
            "centrifugo di [Querschnittsanalyse:un] è trascurato, con [Hinweis:un] da "
            "{kopplung:.0f} % di min(I_y; I_z) (entrambi per impostazione, non verificato "
            "[Norm:nel]). [Torsion:Il] secondo de Saint-Venant, senza [Torsion:sg] da ingobbamento"
            " e senza la distanza tra centro di [Schub:sg] e [Schwerpunkt:sg] (per impostazione, "
            "non verificato [Norm:nel]). Per [Beton:il], anche [Torsion:il] è non fessurata: "
            "[Norm:il] ammette riduzioni per [Riss:i] e [Kriechen:il], ma possono agire in modo "
            "favorevole o sfavorevole (SIA 262:2025, 4.1.4.1.3). [Gleichgewicht:Sg] sul sistema "
            "indeformato (teoria del 1° ordine): vale finché gli effetti del 2° ordine restano "
            "piccoli (4.1.3.2.2); [Kippen:il] e [Knicken:il] vanno verificati."),
    "Steifigkeitsmatrix eines Stabs, in seinen Achsen":
        "Matrice di [Steifigkeit:sg] di [Stab:un], nei suoi [Achse:pl]",
    "Steifigkeitsmatrix eines ebenen Stabs, in seinen Achsen":
        "Matrice di [Steifigkeit:sg] di [Stab:un] piana, nei suoi [Achse:pl]",
    "Steifigkeitsmethode": "[Verfahren:Sg] degli [Verschiebung:pl]",
    "Stellen aus dem Balkensystem": "Punti [Balkensystem:dal]",
    "T-Querschnitt": "[Querschnitt:Sg] a T",
    "Um mindestens eine Achse hält dort nichts die Drehung; sie ist gestrichen und null gesetzt.":
        (
            "Attorno ad almeno un [Achse:sg] nulla vi trattiene [Verdrehung:il]; è eliminata e "
            "posta a zero."),
    "Umfang der Mittellinie": "Perimetro della linea media",
    (
        "V_z = dM_y/dx und V_y = dM_z/dx gelten, wo kein verteiltes Moment liegt. M_z zieht wie "
        "M_y an der Faser auf der positiven Seite seiner Achse (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "V_z = dM_y/dx e V_y = dM_z/dx valgono dove non agisce [Moment:nessun] distribuito. "
            "Come M_y, M_z tende la fibra sul lato positivo del suo [Achse:sg] (per impostazione, "
            "non verificato [Norm:nel])."),
    "Verschiebungen der Knoten": "[Verschiebung:Pl] [Knoten:dei]",
    "Von den Achsen des Systems in die des Stabs":
        "Dagli [Achse:pl] del sistema a quelli [Stab:del]",
    "Zeile {i}: die erste Spalte {m} liegt nicht vor der Diagonale.":
        "Riga {i}: la prima colonna {m} non si trova prima della diagonale.",
    "beide": "entrambi",
    "den Stab": "[Stab:il]",
    "die Last reicht von {von:g} bis {bis:g} m, der Stab ist aber {L:.3f} m lang.":
        "[Last:il] va da {von:g} a {bis:g} m, ma [Stab:il] è lunga {L:.3f} m.",
    "die Last steht bei {von:g} m, der Stab ist aber {L:.3f} m lang.":
        "[Last:il] si trova a {von:g} m, ma [Stab:il] è lunga {L:.3f} m.",
    "ein Teil": "una parte",
    "nicht bestimmbar": "non determinabile",
    "quer": "trasversale",
    "quer y": "trasversale y",
    "quer z": "trasversale z",
    "von der Mittellinie umschlossene Fläche": "area racchiusa dalla linea media",
    "{k.beschreibung}, «{m.name}» (von Hand)": "{k.beschreibung}, «{m.name}» (inserimento manuale)",
    "{k.beschreibung}, «{self.name}» (Bruttoquerschnitt der {self.herkunft})":
        "{k.beschreibung}, «{self.name}» ([Querschnitt:sg] lorda di {self.herkunft})",
    "{k.beschreibung}, «{self.name}» (von Hand)":
        "{k.beschreibung}, «{self.name}» (inserimento manuale)",
    "{lager.name} am Knoten {lager.knoten}: dort ist kein Stab – das Lager hält nichts.":
        (
            "{lager.name} [Knoten:nel] {lager.knoten}: lì non c’è [Stab:nessun] – [Lager:il] non "
            "trattiene nulla."),
    "{n} Unbekannte.": "{n} {n:incognita|incognite}.",
    "{n} Unbekannte: {liste}.": "{n} {n:incognita|incognite}: {liste}.",
    "{ort.stab} bei {ort.stelle:.3f} m": "{ort.stab} a {ort.stelle:.3f} m",
    "{s.beschreibung}, «{name}» aus {m.name}": "{s.beschreibung}, «{name}» in {m.name}",
    "{s.beschreibung}, «{name}» mit E_eq": "{s.beschreibung}, «{name}» con E_eq",
    "{s1.name} und {s2.name} kreuzen sich ohne Knoten – sie sind dort nicht verbunden.":
        "{s1.name} e {s2.name} si incrociano senza [Knoten:sg] – lì non sono collegate.",
    "{stab_.name} hat die Länge null.": "{stab_.name} ha lunghezza nulla.",
    (
        "{stab_.name} ist kein Stab: eine Last darauf trägt nichts. Die Linie braucht Querschnitt "
        "und Material."):
        (
            "{stab_.name} non è [Stab:un]: [Last:un] su di essa non porta nulla. La linea ha "
            "bisogno di [Querschnitt:un] e di [Material:un]."),
    (
        "{stab_.name}, Lastfall «{fall.name}»: das Moment um die Stabachse hat keinen Halt. Mit "
        "Gelenken an beiden Enden trägt der Stab keine Torsion."):
        (
            "{stab_.name}, [Lastfall:sg] «{fall.name}»: [Moment:il] attorno [Achse:al] [Stab:del] "
            "non è trattenuto. Con [Gelenk:pl] a entrambe le estremità, [Stab:il] non porta "
            "[Torsion:nessun]."),
    "{stab_.name}, Lastfall «{fall.name}»: {teil}":
        "{stab_.name}, [Lastfall:sg] «{fall.name}»: {teil}",
    "{stab_.name}: der Knoten «{knoten}» fehlt.": "{stab_.name}: manca [Knoten:il] «{knoten}».",
    (
        "{stab_.name}: die Bettung ist so steif, dass {teile} Stücke nötig wären; gerechnet mit "
        "{hoechstens}. Die Biegelinie ist dort nur genähert."):
        (
            "{stab_.name}: [Bettung:il] è così rigida che servirebbero {teile} pezzi; calcolato "
            "con {hoechstens}. La linea elastica vi è solo approssimata."),
    "{stab_.name}: ein federndes Linienlager braucht einen Stab, der darauf liegt.":
        "{stab_.name}: [Auflager:un] lineare elastico ha bisogno di [Stab:un] che vi poggi.",
    "→ waagrecht": "→ orizzontale",
    "↓ senkrecht": "↓ verticale",
    "{beschreibung}, «{name}» ({herkunft})": "{beschreibung}, «{name}» ({herkunft})",
    "{kombination}, {stab} bei x = {x:.2f} m": "{kombination}, {stab} a x = {x:.2f} m",
    "{kombination}, {stab} bei x = {x:.2f} m links":
        "{kombination}, {stab} a x = {x:.2f} m a sinistra",
    "{kombination}, {stab} bei x = {x:.2f} m rechts":
        "{kombination}, {stab} a x = {x:.2f} m a destra",
    "in z": "in z",
    (
        "Ein Lager, das sich verschiebt oder dreht, gibt diese Verschiebung u_s vor. Hält es fest,"
        " geht sie über die Steifigkeit der Stäbe als Last −K_fs · u_s ein, und die Enden der "
        "Stäbe verschieben sich um d_s mehr. An einer Feder verschiebt sich ihr Fusspunkt: sie "
        "zieht mit k_F · u_s."):
        (
            "[Auflager:Un] che si sposta o ruota impone questo [Verschiebung:sg] u_s. Se è fisso, "
            "lo [Verschiebung:sg] entra attraverso [Steifigkeit:il] [Stab:dei] come [Last:sg] "
            "−K_fs · u_s, e le estremità [Stab:dei] si spostano di d_s in più. Su una molla, il "
            "suo piede si sposta: tira con k_F · u_s."),
    "Keine Unbekannte – jeder Knoten ist ganz gehalten.":
        "Nessuna incognita – ogni [Knoten:sg] è completamente vincolato.",
    "Lager, die sich verschieben oder drehen": "[Auflager:Pl] che si spostano o ruotano",
    (
        "Lagerverdrehung am Knoten {last.knoten} (Fall «{fall.name}»): dort hält kein Lager die "
        "Drehung, fest oder mit einer Feder."):
        (
            "[Verdrehung:Sg] [Auflager:del] [Knoten:nel] {last.knoten} (caso «{fall.name}»): lì "
            "[Auflager:nessun] trattiene [Verdrehung:il], fisso o con una molla."),
    (
        "Lagerverschiebung am Knoten {last.knoten} (Fall «{fall.name}»): dort hält kein Lager in "
        "dieser Richtung, fest oder mit einer Feder."):
        (
            "[Verschiebung:Sg] [Auflager:del] [Knoten:nel] {last.knoten} (caso «{fall.name}»): lì "
            "[Auflager:nessun] trattiene in questa direzione, fisso o con una molla."),
    (
        "Lagerverschiebung am Knoten {last.knoten} (Fall «{fall.name}»): dort ist kein Stab, den "
        "sie verschiebt."):
        (
            "[Verschiebung:Sg] [Auflager:del] [Knoten:nel] {last.knoten} (caso «{fall.name}»): lì "
            "non c’è [Stab:nessun] da spostare."),
    "Vorgegebene Verschiebungen der Lager": "[Verschiebung:Pl] imposti [Auflager:dei]",
    "Durchbiegung gegenüber den Auflagern": "[Durchbiegung:Sg] dagli [Auflager:pl]",
    "{feld} (Kragarm)": "{feld} ([Kragarm:sg])",
    (
        "Die Durchbiegung w zählt gegenüber den Auflagern (SIA 262:2025, 4.4.3.1.1), beim Kragarm "
        "über die doppelte Länge (SIA 260:2013, 1.2.2). Knoten im Feld unterbrechen sie nicht. "
        "Hängt an einem Knoten noch ein anderer Stab, gilt das strengere: das Feld bis zu ihm oder"
        " das über ihn hinweg (nach Vorgabe, nicht nachgeschlagen). w gilt kurzzeitig, mit dem "
        "eingesetzten E und dem ungerissenen Querschnitt, beim Beton die untere Grenze (SIA "
        "262:2025, 4.4.3.2.2); Risse und Kriechen fehlen."):
        (
            "[Durchbiegung:Il] w si misura dagli [Auflager:pl] (SIA 262:2025, 4.4.3.1.1), per "
            "[Kragarm:un] sul doppio della lunghezza (SIA 260:2013, 1.2.2). [Knoten:I] [Feld:nel] "
            "non la interrompono. Se a [Knoten:un] è collegato un altro elemento, vale la lettura "
            "più severa: [Feld:il] fino a esso o quella che lo supera (per impostazione, non "
            "verificato [Norm:nel]). w vale a breve termine, con l’E inserito e [Querschnitt:il] "
            "non fessurata, per [Beton:il] il limite inferiore (SIA 262:2025, 4.4.3.2.2); [Riss:i]"
            " e [Kriechen:il] non sono considerate."),
    (
        "Die Durchbiegungen f_y und f_z zählen gegenüber den Auflagern, in y und z des Stabs (SIA "
        "262:2025, 4.4.3.1.1), beim Kragarm über die doppelte Länge (SIA 260:2013, 1.2.2). Knoten "
        "im Feld unterbrechen sie nicht. Hängt an einem Knoten noch ein anderer Stab, gilt das "
        "strengere: das Feld bis zu ihm oder das über ihn hinweg (nach Vorgabe, nicht "
        "nachgeschlagen). Sie gelten kurzzeitig, mit dem eingesetzten E und dem ungerissenen "
        "Querschnitt; Risse und Kriechen fehlen."):
        (
            "[Durchbiegung:I] f_y e f_z si misurano dagli [Auflager:pl], in y e z [Stab:del] (SIA "
            "262:2025, 4.4.3.1.1), per [Kragarm:un] sul doppio della lunghezza (SIA 260:2013, "
            "1.2.2). [Knoten:I] [Feld:nel] non le interrompono. Se a [Knoten:un] è collegato un "
            "altro elemento, vale la lettura più severa: [Feld:il] fino a esso o quella che lo "
            "supera (per impostazione, non verificato [Norm:nel]). Valgono a breve termine, con "
            "l’E inserito e [Querschnitt:il] non fessurata; [Riss:i] e [Kriechen:il] non sono "
            "considerate."),
    "aus|herkunft": "da",
    "Der grösste und der kleinste Wert aus allen Kombinationen der Tragsicherheit":
        "Il valore più grande e il più piccolo tra tutte le combinazioni per [Tragsicherheit:il]",
    "Der grösste und der kleinste Wert aus allen Kombinationen des Gebrauchs":
        (
            "Il valore più grande e il più piccolo tra tutte le combinazioni per "
            "[Gebrauchstauglichkeit:il]"),
    "Der grösste und der kleinste Wert aus den Kombinationen, die angeklickt sind":
        "Il valore più grande e il più piccolo tra le combinazioni selezionate",
    "Der grösste und der kleinste Wert aus den häufigen Kombinationen":
        "Il valore più grande e il più piccolo tra le combinazioni frequenti",
    "Der grösste und der kleinste Wert aus den quasi-ständigen Kombinationen":
        "Il valore più grande e il più piccolo tra le combinazioni quasi permanenti",
    "Der grösste und der kleinste Wert aus den seltenen Kombinationen":
        "Il valore più grande e il più piccolo tra le combinazioni rare",
    (
        "Der kleinste und der grösste Wert aus {n} Kombinationen, je mit der, aus der er kommt. "
        "Werte aus verschiedenen Kombinationen wirken nicht gleichzeitig."):
        (
            "Il valore più piccolo e il più grande tra {n} combinazioni, ciascuno con quella da "
            "cui proviene. Valori di combinazioni diverse non agiscono contemporaneamente."),
    "Umhüllende GZT": "Inviluppo SLU",
    "Umhüllende GZG": "Inviluppo SLE",
    "Umhüllende GZG selten": "Inviluppo SLE raro",
    "Umhüllende GZG häufig": "Inviluppo SLE frequente",
    "Umhüllende GZG quasi-ständig": "Inviluppo SLE quasi permanente",
    "Umhüllende, eigene Wahl": "Inviluppo, scelta propria",
    (
        "Ausgeschrieben sind die Lastfälle, die Kombinationen von Hand und die, die im ganzen "
        "System etwas bestimmen: den kleinsten oder den grössten Wert einer Schnittgrösse oder die"
        " strengste Durchbiegung. {n} {n:weitere steht|weitere stehen} nur in den Tabellen oben."):
        (
            "Sono riportati per esteso [Lastfall:i], le combinazioni a mano e quelle che "
            "determinano qualcosa nell’intero sistema: il valore più piccolo o più grande di "
            "[Schnittgrösse:un] o [Durchbiegung:il] più severa. {n} {n:altra figura|altre "
            "figurano} solo nelle tabelle qui sopra."),
    (
        "Aus dem Balkensystem «{self.system}»: {self.wahl}, {aufgezaehlt_self_staebe}. Je "
        "Kombination über diese Stäbe zusammen die Stellen mit {regel} – was überall null ist, "
        "gibt keine –, je mit den übrigen Schnittgrössen an derselben Stelle. Jede ist ein "
        "Lastfall. Wo etwas springt, sagt ihr Name die Seite – links zum Anfang des Stabs hin, "
        "rechts zu seinem Ende –, und hat eine Grösse dort ihren Extremwert auf beiden Seiten, "
        "zählen beide."):
        (
            "[Balkensystem:Dal] «{self.system}»: {self.wahl}, {aufgezaehlt_self_staebe}. Per ogni "
            "combinazione, su queste [Stab:pl] insieme, i punti con {regel} – ciò che è nullo "
            "ovunque non ne dà nessuno –, ciascuno con le altre [Schnittgrösse:pl] nello stesso "
            "punto. Ognuno è [Lastfall:un]. Dove qualcosa salta, il suo nome indica il lato – "
            "sinistra verso l’inizio [Stab:del], destra verso la sua fine –, e se una grandezza ha"
            " lì il suo valore estremo su entrambi i lati, contano entrambi."),
    (
        "Das sind die äussersten Werte über alle Kombinationen. Gerechnet sind alle {n} Stellen "
        "aus {kombinationen} Kombinationen."):
        (
            "Questi sono i valori estremi su tutte le combinazioni. Sono calcolati tutti i {n} "
            "punti di {kombinationen} combinazioni."),
    "Gebrauch, häufig: ihre Stellen gehen in die Stahlspannung gegen das Fliessen.":
        (
            "[Gebrauchstauglichkeit:Sg], frequente: i loro punti entrano [Spannung:nel] "
            "dell’acciaio contro lo snervamento."),
    "Gebrauch, quasi-ständig: ihre Stellen gehen in die Stahlspannung aus der Rissbreite.":
        (
            "[Gebrauchstauglichkeit:Sg], quasi permanente: i loro punti entrano [Spannung:nel] "
            "dell’acciaio [Rissbreite:dal]."),
    "Kombinationen unter {arten} gehen in keinen Nachweis dieser Analyse.":
        "Le combinazioni sotto {arten} non entrano in nessuna [Nachweis:sg] di questa analisi.",
    "Tragsicherheit: ihre Stellen gehen in jeden Nachweis, der je Lastfall rechnet.":
        (
            "[Tragsicherheit:Sg]: i loro punti entrano in ogni [Nachweis:sg] calcolata per "
            "[Lastfall:sg]."),
    "«{titel}»": "«{titel}»",
    "Aus dem Balkensystem kommt keine Kombination.":
        "[Balkensystem:Il] non fornisce alcuna combinazione.",
    (
        "Aus dem Balkensystem «{system}»: {enden}. Je Kombination der Tragsicherheit die "
        "Schnittgrössen gleich neben dem Knoten; jede ist eine Kombination dieser Verbindung."):
        (
            "[Balkensystem:Dal] «{system}»: {enden}. Per ogni combinazione di [Tragsicherheit:sg],"
            " [Schnittgrösse:i] subito accanto [Knoten:al]; ognuna è una combinazione di questo "
            "collegamento."),
    (
        "Das Gelenk der Verbindung liegt im Knoten des Systems. Es zählen nur die Kräfte dieses "
        "Stabs: was sonst noch am Knoten zieht oder drückt, eine Last, ein Lager oder ein anderer "
        "Stab, geht nicht durch diese Verbindung."):
        (
            "[Gelenk:Il] del collegamento si trova [Knoten:nel] del sistema. Contano solo le forze"
            " di questa [Stab:sg]: ciò che altrimenti tira o spinge [Knoten:nel], [Last:un], "
            "[Lager:un] o un’altra [Stab:sg], non passa per questo collegamento."),
    "Das sind die äussersten Werte. Gerechnet sind alle {n}.":
        "Questi sono i valori estremi. Sono calcolate tutte le {n}.",
    "Die äussersten Kräfte": "Le forze estreme",
    "Kräfte vom Stabende": "Forze all’estremità [Stab:del]",
    (
        "V und M sind vom Knoten in den Stab hinein geschaut, unten ist die Seite der "
        "gestrichelten Faser: am Ende des Stabs kehrt sich V um."):
        (
            "V e M sono visti [Knoten:dal] verso l’interno [Stab:del], con il lato della fibra "
            "tratteggiata in basso: alla fine [Stab:del], V cambia segno."),
    "{stab} am Anfang": "{stab} all’inizio",
    "{stab} am Ende": "{stab} alla fine",
}
