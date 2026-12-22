# Die Sätze aus web/js/bs*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "A und I nach den Formeln der Vorlage, Masse in mm":
        "A e I secondo le formule [Vorlage:del], dimensioni in mm",
    "A und I von Hand": "A e I a mano",
    "A und I_y des Bruttoquerschnitts der gewählten Querschnittsanalyse":
        "A e I_y [Querschnitt:del] lorda [Querschnittsanalyse:del] scelta",
    (
        "A, I_y und I_z des Bruttoquerschnitts der gewählten Querschnittsanalyse, y waagrecht bei "
        "β = 0; I_T rechnet sie dafür numerisch, ohne Bewehrung. I_yz bleibt aussen vor; ist es "
        "gross, sagt es ein Hinweis"):
        (
            "A, I_y e I_z [Querschnitt:del] lorda [Querschnittsanalyse:del] scelta, y orizzontale "
            "per β = 0; I_T è calcolato numericamente, senza [Bewehrung:sg]. I_yz è trascurato; se"
            " è grande, lo segnala [Hinweis:un]"),
    "A, I_y, I_z und I_T nach den Formeln der Vorlage, Masse in mm":
        "A, I_y, I_z e I_T secondo le formule [Vorlage:del], dimensioni in mm",
    "A, I_y, I_z und I_T von Hand": "A, I_y, I_z e I_T a mano",
    "Angeschrieben": "Valori indicati",
    "Anlegen unter «Statik-Analyse» mit «+ Diagramm».":
        "Da creare in «Analisi statica» con «+ [Diagramm:Sg]».",
    "Ansicht": "[Ansicht:Sg]",
    "Auf eine Linie oder einen Knoten klicken.": "Cliccare su una linea o [Knoten:un].",
    "Aus welcher Richtung das Diagramm das System zeigt":
        "Da quale direzione [Diagramm:il] mostra il sistema",
    "Bettung · gesetzt": "[Bettung:Sg] · impostata",
    "Bettungsziffer je Meter Stab": "[Bettungsmodul:Sg] per metro di [Stab:sg]",
    "Diagramm wird gerechnet …": "[Diagramm:Sg] in [Berechnung:sg] …",
    (
        "Die Materialien: Knopf «Material» unter der Zeichnung – «gemäss Querschnitt»: der Beton "
        "der Platte oder Analyse"):
        (
            "[Material:I]: pulsante «[Material:Sg]» sotto [Zeichnung:il] – «secondo "
            "[Querschnitt:il]»: [Beton:il] [Platte:del] o dell’analisi"),
    "Die Querschnitte: Knopf «Querschnitte» unter der Zeichnung":
        "[Querschnitt:I]: pulsante «[Querschnitt:Pl]» sotto [Zeichnung:il]",
    "Die Richtungen darunter passen zu keiner Vorwahl":
        "Le direzioni sotto non corrispondono a nessuna preimpostazione",
    "Die gestrichelte Faser: dort zieht ein positives Moment":
        "La fibra tratteggiata: lì [Moment:un] positivo produce trazione",
    "Diese Richtung bezieht sich auf einen Stab – auf eine Linie klicken.":
        "Questa direzione si riferisce a [Stab:un] – cliccare su una linea.",
    "Drehachse": "[Achse:Sg] di [Verdrehung:sg]",
    "Drehung": "[Verdrehung:Sg]",
    "Drehung im Rechtssinn": "[Verdrehung:Sg] destrorsa",
    "Drehwinkel β": "[Verdrehung:Sg] β",
    "E und ρ von Hand, etwa für Holz": "E e ρ a mano, ad es. per [Holz:il]",
    "E, ρ und G von Hand, etwa für Holz": "E, ρ e G a mano, ad es. per [Holz:il]",
    (
        "EA, EI am Bruttoquerschnitt, beim Beton ungerissen und ohne Bewehrung (SIA 262:2025, "
        "4.1.4.1.3); Theorie 1. Ordnung"):
        (
            "EA, EI [Querschnitt:sul] lorda, per [Beton:il] non fessurato e senza [Bewehrung:sg] "
            "(SIA 262:2025, 4.1.4.1.3); teoria del 1° ordine"),
    (
        "EA, EI_y, EI_z und GI_T am Bruttoquerschnitt, beim Beton ungerissen und ohne Bewehrung "
        "(SIA 262:2025, 4.1.4.1.3); Theorie 1. Ordnung, Torsion nach St. Venant ohne "
        "Wölbkrafttorsion"):
        (
            "EA, EI_y, EI_z e GI_T [Querschnitt:sul] lorda, per [Beton:il] non fessurato e senza "
            "[Bewehrung:sg] (SIA 262:2025, 4.1.4.1.3); teoria del 1° ordine, [Torsion:sg] di "
            "Saint-Venant senza [Torsion:sg] da ingobbamento"),
    "Ein Moment positiv im Gegenuhrzeigersinn": "[Moment:Un] è positivo in senso antiorario",
    "Ein Moment positiv im Rechtssinn um seine Drehachse":
        (
            "[Moment:Un] è positivo secondo la regola della mano destra attorno al suo [Achse:sg] "
            "di [Verdrehung:sg]"),
    "Eine verteilte Last gehört auf eine Linie – dort klicken.":
        "[Last:Un] distribuito va su una linea – cliccare lì.",
    "Faser": "Fibra",
    "Faser auf der Seite von z": "Fibra dal lato di z",
    "Federsteifigkeit in {richtung}": "[Steifigkeit:Sg] della molla in {richtung}",
    "Grenzwerte je Fall": "Valori estremi per caso",
    "Halt in {richtung}": "Vincolo in {richtung}",
    (
        "In einer Richtung des Systems je Meter Projektion statt je Meter Stab – wie Schnee auf "
        "einem geneigten Dach"):
        (
            "In una direzione del sistema, per metro di proiezione invece che per metro di "
            "[Stab:sg] – come [Schnee:il] su [Dach:un] inclinato"),
    "Kein Lager": "[Auflager:Nessun]",
    "Kein Lastfall gewählt – oben neben «Last» einen wählen.":
        "[Lastfall:Nessun] scelto – sceglierne uno in alto, accanto a «[Last:Sg]».",
    "Kein Lastfall.": "[Lastfall:Nessun].",
    "Kein Moment": "[Moment:Nessun]",
    "Keine Momente, wie ein Kugelgelenk": "[Moment:Nessun], come un giunto sferico",
    "Knoten {knoten}": "[Knoten:Sg] {knoten}",
    (
        "Lager des Knotens – gelenkig hält jede Verschiebung, verschieblich nur die lotrechte, "
        "eingespannt alles; darunter jede Richtung für sich"):
        (
            "[Auflager:Sg] [Knoten:del] – incernierato blocca ogni [Verschiebung:sg], scorrevole "
            "solo quello verticale, incastrato tutto; sotto, ogni direzione a sé"),
    "Lagerkraft nach oben positiv": "[Auflagerkraft:Sg] positiva verso l’alto",
    "Lagerkraft positiv entlang der Achsen des Systems":
        "[Auflagerkraft:Sg] positiva lungo [Achse:i] del sistema",
    "Lagerkräfte auf das Tragwerk": "[Auflagerkraft:Pl] [Tragwerk:sul]",
    "Last – auf eine Linie klicken, eine Einzellast oder ein Moment auch an einen Knoten":
        "[Last:Sg] – cliccare su una linea; [Einzellast:un] o [Moment:un] anche su [Knoten:un]",
    "Last ↓ positiv": "[Last:Sg] ↓ positivo",
    "Linie – ein Stab, sobald sie einen Querschnitt hat":
        "Linea – [Stab:un] appena ha [Querschnitt:un]",
    "Linienlager {lager}: fest oder gebettet":
        "[Auflager:Pl] lineari {lager}: fissi o su [Bettung:sg]",
    "M > 0 zieht dort · N > 0 ist Zug": "M > 0 tende lì · N > 0 è trazione",
    "M_y > 0 zieht dort": "M_y > 0 tende lì",
    (
        "Mit dem Material «gemäss Querschnitt» stehen nur Querschnitte aus einer Platte oder "
        "Querschnittsanalyse zur Wahl – nur sie bringen einen Beton mit."):
        (
            "Con [Material:il] «secondo [Querschnitt:il]» si possono scegliere solo "
            "[Querschnitt:pl] da [Platte:un] o da [Querschnittsanalyse:un] – solo esse portano con"
            " sé [Beton:un]."),
    (
        "N > 0 Zug; M_y > 0 zieht an der gestrichelten Faser, auf der Seite von z; M_z > 0 an der "
        "Seite von y; T dreht im Rechtssinn um x"):
        (
            "N > 0 trazione; M_y > 0 tende la fibra tratteggiata, dal lato di z; M_z > 0 dal lato "
            "di y; T ruota secondo la regola della mano destra attorno a x"),
    "N > 0 ist Zug": "N > 0 è trazione",
    "Noch kein Diagramm.": "Ancora [Diagramm:nessun].",
    "Noch nicht gerechnet.": "Non ancora calcolato.",
    "Positiv in Pfeilrichtung": "Positivo nel verso indicato",
    (
        "Positiv in Pfeilrichtung: senkrecht nach unten, in x, y oder z des Systems, längs vom "
        "Anfang zum Ende, quer in y oder z des Stabs"):
        (
            "Positivo nel verso indicato: verticalmente verso il basso, in x, y o z del sistema, "
            "longitudinalmente dall’inizio alla fine, trasversalmente in y o z [Stab:del]"),
    (
        "Positiv in Pfeilrichtung: senkrecht nach unten, quer zur gestrichelten Faser, längs vom "
        "Anfang zum Ende"):
        (
            "Positivo nel verso indicato: verticalmente verso il basso, trasversalmente verso la "
            "fibra tratteggiata, longitudinalmente dall’inizio alla fine"),
    "Senkrecht und waagrecht je Meter Projektion statt je Meter Stab":
        "In verticale e orizzontale per metro di proiezione invece che per metro di [Stab:sg]",
    "Stab {stab}": "[Stab:Sg] {stab}",
    (
        "Um welche Achse das Moment dreht: senkrecht nach unten, x, y oder z des Systems, längs – "
        "ein Torsionsmoment – oder quer in y oder z des Stabs"):
        (
            "Attorno a quale [Achse:sg] ruota [Moment:il]: verticalmente verso il basso, x, y o z "
            "del sistema, longitudinale – [Torsionsmoment:un] – o trasversale in y o z [Stab:del]"),
    "Unter «Statik-Analyse» einen Lastfall oder eine Kombination wählen.":
        "Scegliere [Lastfall:un] o una combinazione in «Analisi statica».",
    "Verschiedene Arten – ihre Werte einzeln bearbeiten.":
        "Tipi diversi – modificarne i valori singolarmente.",
    "Wert am Ende der Linie – leer: wie am Anfang":
        "Valore alla fine della linea – vuoto: come all’inizio",
    (
        "Wie weit der Querschnitt um die Achse des Stabs gedreht ist – er dreht y und z des Stabs,"
        " die gestrichelte Faser und die Linienlager quer"):
        (
            "Di quanto [Querschnitt:il] è ruotata attorno [Achse:al] [Stab:del] – ruota y e z "
            "[Stab:del], la fibra tratteggiata e [Auflager:i] lineari trasversali"),
    "Wo die Last steht: in % der Linie ab ihrem Anfang":
        "Dove si trova [Last:il]: in % della linea dal suo inizio",
    "Zu welchem Lastfall die Lasten gehören": "[Lastfall:Il] a cui appartengono [Last:i]",
    "Zugseite": "Lato teso",
    (
        "auf der Seite von z: an einem Stab, der waagrecht liegt, unten – «Umkehren» tauscht "
        "Anfang und Ende und dreht β so, dass der Querschnitt bleibt, wie er steht"):
        (
            "dal lato di z: in basso per [Stab:un] orizzontale – «Inverti» scambia inizio e fine e"
            " ruota β in modo che [Querschnitt:il] resti com’è"),
    (
        "der Schubmodul für die Torsion: G_cm = E_cm / (2 · (1 + ν_c)) des Betons, G_a des "
        "Baustahls (SIA 263:2013, 3.2.2.1)"):
        (
            "il modulo di [Schub:sg] per [Torsion:il]: G_cm = E_cm / (2 · (1 + ν_c)) [Beton:del], "
            "G_a [Baustahl:del] (SIA 263:2013, 3.2.2.1)"),
    "der Stab mit dem Wert steht klein daneben":
        "[Stab:il] corrispondente è indicata in piccolo accanto",
    "die Lagerkräfte auf das Tragwerk": "[Auflagerkraft:i] [Tragwerk:sul]",
    "die Lagerkräfte und -momente auf das Tragwerk":
        "[Auflagerkraft:i] e [Moment:i] vincolari [Tragwerk:sul]",
    "die Werte an den Enden und je Stab die grössten, mit Punkt und Stelle":
        "i valori alle estremità e i massimi per [Stab:sg], con punto e posizione",
    (
        "die Zugseite: an einer neuen Linie unten, an einer senkrechten links – im Fenster des "
        "Stabs umzuschalten; die Lasten bleiben dabei, wo sie wirken"):
        (
            "il lato teso: in basso su una nuova linea, a sinistra su una verticale – da cambiare "
            "nella finestra [Stab:del]; [Last:i] restano dove agiscono"),
    (
        "drehen: mit der rechten Maustaste ziehen, oder mit der linken bei gedrückter Alt-Taste – "
        "Alt mit einem Klick setzt einen Punkt ohne Fangen; oder ein Knopf: 3D, x-y, x-z, y-z; E "
        "legt die Arbeitsebene durch den gefangenen Punkt"):
        (
            "ruotare: trascinare con il tasto destro del mouse, o con il sinistro tenendo premuto "
            "Alt – Alt con un clic pone un punto senza aggancio; oppure un pulsante: 3D, x-y, x-z,"
            " y-z; E fa passare la giacitura di lavoro per il punto agganciato"),
    "ein Lastfall oder eine Kombination – gerechnet wird jeder Fall":
        "[Lastfall:un] o una combinazione – si calcola ogni caso",
    (
        "ein Stahlprofil aus der Tabelle – A und I_y oder I_z aus seinen Massen, in cm² und cm⁴; y"
        " ist die starke Achse, der Steg liegt dann in der Ebene des Rahmens"):
        (
            "[Profil:un] in acciaio dalla tabella – A e I_y o I_z dalle sue dimensioni, in cm² e "
            "cm⁴; y è [Achse:il] forte, [Steg:il] giace allora nella giacitura [Rahmen:del]"),
    (
        "ein Stahlprofil aus der Tabelle – y ist die starke Achse; bei β = 0 steht der Steg in der"
        " lotrechten Ebene des Stabs, gedreht wird mit dem Drehwinkel β der Linie"):
        (
            "[Profil:un] in acciaio dalla tabella – y è [Achse:il] forte; per β = 0 [Steg:il] sta "
            "nella giacitura verticale [Stab:del], si ruota con [Verdrehung:il] β della linea"),
    "ein Streifen b × h der gewählten Platte": "una striscia b × h [Platte:del] scelta",
    (
        "ein Streifen b × h der gewählten Platte – b waagrecht bei β = 0: I_y = b · h³ / 12, I_z ="
        " h · b³ / 12, I_T des Rechtecks"):
        (
            "una striscia b × h [Platte:del] scelta – b orizzontale per β = 0: I_y = b · h³ / 12, "
            "I_z = h · b³ / 12, I_T del rettangolo"),
    "einer aus dem Projekt: E = E_a und ρ_a (SIA 263:2013, 3.2.2.1)":
        "[Projekt:dal]: E = E_a e ρ_a (SIA 263:2013, 3.2.2.1)",
    (
        "einer aus dem Projekt: E = E_cm und ρ des Stahlbetons, die Bewehrung steckt darin – zu "
        "ändern in der App «Materialien»"):
        (
            "[Projekt:dal]: E = E_cm e ρ [Stahlbeton:del], [Bewehrung:il] è inclusa – da "
            "modificare nell’app «[Material:Pl]»"),
    "eingespannt": "incastrato",
    "für das Eigengewicht ρ · g · A, mit g = 10 m/s²":
        "per [Eigengewicht:il] ρ · g · A, con g = 10 m/s²",
    "gelenkig": "incernierato",
    "gestrichelte Faser: die Zugseite": "fibra tratteggiata: il lato teso",
    "grösste Verschiebung {u} mm · überhöht {faktor}-fach":
        "massimo [Verschiebung:sg] {u} mm · amplificato {faktor}×",
    "im Gegenuhrzeigersinn positiv, ebenso Momentlasten":
        "positiva in senso antiorario, così come [Moment:i] applicati",
    "im Rechtssinn um ihre Achse, ebenso Momentlasten":
        (
            "secondo la regola della mano destra attorno al suo [Achse:sg], così come [Moment:i] "
            "applicati"),
    "je Richtung": "per direzione",
    "je Stab der Verlauf, positiv auf der Seite der gestrichelten Faser":
        "l’andamento per [Stab:sg], positivo dal lato della fibra tratteggiata",
    (
        "je Stab der Verlauf: M_y und V_z zur Seite von z des Stabs, M_z und V_y zur Seite von y; "
        "N und T dort, wo man sie besser sieht"):
        (
            "l’andamento per [Stab:sg]: M_y e V_z verso il lato z [Stab:del], M_z e V_y verso il "
            "lato y; N e T dove si vedono meglio"),
    "je Stab die Verdrehung φ des Querschnitts in mrad, im Gegenuhrzeigersinn positiv":
        "per [Stab:sg] [Verdrehung:il] φ [Querschnitt:del] in mrad, positiva in senso antiorario",
    "je m Projektion": "per m di proiezione",
    "kein": "nessuno",
    "keine Verschiebung": "[Verschiebung:nessun]",
    "links": "sinistra",
    "nach Baustatik: N > 0 Zug, M > 0 zieht an der gestrichelten Faser, dM/dx = V − m":
        "secondo la statica: N > 0 trazione, M > 0 tende la fibra tratteggiata, dM/dx = V − m",
    "oben": "sopra",
    (
        "positiv in Pfeilrichtung: senkrecht nach unten, in x, y oder z des Systems, längs vom "
        "Anfang zum Ende, quer in y oder z des Stabs"):
        (
            "positivo nel verso indicato: verticalmente verso il basso, in x, y o z del sistema, "
            "longitudinalmente dall’inizio alla fine, trasversalmente in y o z [Stab:del]"),
    (
        "positiv in Pfeilrichtung: senkrecht nach unten, waagrecht nach rechts, quer zur "
        "gestrichelten Faser, längs vom Anfang zum Ende"):
        (
            "positivo nel verso indicato: verticalmente verso il basso, orizzontalmente verso "
            "destra, trasversalmente verso la fibra tratteggiata, longitudinalmente dall’inizio "
            "alla fine"),
    "projiziert": "proiettato",
    "rechts": "destra",
    "unten": "sotto",
    "verschieblich": "scorrevole",
    (
        "vom Material des Stabs – «gemäss Querschnitt» E₀ = E_cm des Betons der Platte oder "
        "Analyse, auf Wunsch E_eq bei N und M, für EA und EI (für EA eine Näherung)"):
        (
            "[Material:dal] [Stab:del] – «secondo [Querschnitt:il]» E₀ = E_cm [Beton:del] "
            "[Platte:del] o dell’analisi, a richiesta E_eq per N e M, per EA e EI (per EA "
            "[Näherung:un])"),
    (
        "vom Material des Stabs – «gemäss Querschnitt» E₀ = E_cm des Betons der Platte oder "
        "Analyse, auf Wunsch E_eq bei N und M, für EA, EI_y und EI_z (für EA und EI_z eine "
        "Näherung); GI_T bleibt bei G_cm"):
        (
            "[Material:dal] [Stab:del] – «secondo [Querschnitt:il]» E₀ = E_cm [Beton:del] "
            "[Platte:del] o dell’analisi, a richiesta E_eq per N e M, per EA, EI_y e EI_z (per EA "
            "e EI_z [Näherung:un]); GI_T resta a G_cm"),
    "wie Anfang": "come inizio",
    (
        "wie die Linie M–E_eq der Spannung-Dehnung-Analyse: ungerissen bis zum Rissmoment, darüber"
        " gerissen; M > 0 zieht unten – bei einer Platte immer in x-Richtung, Zug unten"):
        (
            "come la linea M–E_eq dell’analisi [Spannung:sg]-[Dehnung:sg]: non fessurato fino "
            "[Rissmoment:al], fessurato oltre; M > 0 tende in basso – per [Platte:un] sempre in "
            "direzione x, trazione in basso"),
    "wählt man an der Linie: der Beton ihrer Platte oder Analyse":
        "si sceglie sulla linea: [Beton:il] della sua [Platte:sg] o analisi",
    "wählt man an der Linie: der Beton ihrer Platte oder Analyse, mit E_cm und G_cm":
        "si sceglie sulla linea: [Beton:il] della sua [Platte:sg] o analisi, con E_cm e G_cm",
    "x nach rechts, z nach oben, m": "x verso destra, z verso l’alto, m",
    "x nach rechts, z nach oben; Verschiebungen positiv entlang der Achsen":
        "x verso destra, z verso l’alto; [Verschiebung:i] positivi lungo [Achse:i]",
    "x und y waagrecht, z nach oben, ein Rechtssystem; Verschiebungen positiv entlang der Achsen":
        (
            "x e y orizzontali, z verso l’alto, un sistema destrorso; [Verschiebung:i] positivi "
            "lungo [Achse:i]"),
    "x und y waagrecht, z nach oben, m": "x e y orizzontali, z verso l’alto, m",
    (
        "x vom Anfang zum Ende, z nach unten in der lotrechten Ebene durch den Stab, y = z × x; an"
        " einem lotrechten Stab ist y die Achse −y des Systems. Der Drehwinkel β dreht y und z im "
        "Rechtssinn um x"):
        (
            "x dall’inizio alla fine, z verso il basso nella giacitura verticale passante per "
            "[Stab:il], y = z × x; per [Stab:un] verticale y è [Achse:il] −y del sistema. "
            "[Verdrehung:Il] β ruota y e z secondo la regola della mano destra attorno a x"),
    "{art} in {einheit}": "{art} in {einheit}",
    "{fall} (Kombination)": "{fall} (combinazione)",
    "{gelenk} am Anfang": "{gelenk} all’inizio",
    "{gelenk} am Ende": "{gelenk} alla fine",
    "{groessen} in {einheit}": "{groessen} in {einheit}",
    "{n} Knoten": "{n} [Knoten:pl]",
    "{n} Lasten": "{n} [Last:pl]",
    "{stab} bei x = {x} m": "{stab} a x = {x} m",
    "über jedem Diagramm: 3D, x-y, x-z oder y-z – nur fürs Auge, sie wird nicht gespeichert":
        (
            "sopra ogni [Diagramm:sg]: 3D, x-y, x-z o y-z – solo per la visualizzazione, non viene"
            " salvata"),
    "– Material wählen –": "– scegliere [Material:un] –",
    "– kein Stab –": "– [Stab:nessun] –",
    "– kein Stab: noch kein Querschnitt –": "– [Stab:nessun]: ancora [Querschnitt:nessun] –",
    "– noch kein Material im System –": "– ancora [Material:nessun] nel sistema –",
    "Ein Lager, das sich verschiebt oder dreht, gehört an einen Knoten – dort klicken.":
        "[Auflager:Un] che si sposta o ruota va su [Knoten:un] – cliccare lì.",
    "Eine Lagerverdrehung positiv im Gegenuhrzeigersinn":
        "Una [Verdrehung:sg] [Auflager:del] è positiva in senso antiorario",
    "Eine Lagerverdrehung positiv im Rechtssinn um ihre Drehachse":
        (
            "Una [Verdrehung:sg] [Auflager:del] è positiva secondo la regola della mano destra "
            "attorno al suo [Achse:sg] di [Verdrehung:sg]"),
    (
        "Verteilt liegt eine Last auf der ganzen Linie; einzeln dort, wo geklickt wird, oder an "
        "einem Knoten. Ein Lager, das sich verschiebt oder dreht, an seinem Knoten."):
        (
            "[Last:Un] distribuito copre tutta la linea; uno singolo va dove si clicca, o su "
            "[Knoten:un]. [Auflager:Un] che si sposta o ruota, sul suo [Knoten:sg]."),
    "{was}: auf eine Linie klicken": "{was}: cliccare su una linea",
    "{was}: auf eine Linie oder einen Knoten klicken": "{was}: cliccare su una linea o [Knoten:un]",
    "{was}: auf einen Knoten mit Lager klicken": "{was}: cliccare su [Knoten:un] con [Auflager:un]",
    "Ein Vielfaches von EA, etwa 2 oder 1/3 – ∞, getippt auch «inf»: der Stab dehnt sich nicht":
        (
            "Un multiplo di EA, ad esempio 2 o 1/3 – ∞, digitato anche «inf»: [Stab:il] non si "
            "allunga"),
    "Ein Vielfaches von EI, etwa 2 oder 1/3 – ∞, getippt auch «inf»: der Stab biegt sich nicht":
        (
            "Un multiplo di EI, ad esempio 2 o 1/3 – ∞, digitato anche «inf»: [Stab:il] non si "
            "inflette"),
    "Ein neuer Stab hat 1 · EI und 1 · EA – zu ändern, wenn er gewählt ist.":
        "Una nuova [Stab:sg] ha 1 · EI e 1 · EA – da modificare quando è selezionata.",
    (
        "L die Bezugslänge, EI und EA die Steifigkeiten, k und k_φ die Federn, q, F und M die "
        "Lasten – jede Zahl ist ein Vielfaches davon, genau als Bruch: 1/3, 0.25, ∞"):
        (
            "L la lunghezza di riferimento, EI e EA [Steifigkeit:i], k e k_φ le molle, q, F e M "
            "[Last:i] – ogni numero ne è un multiplo, esatto come frazione: 1/3, 0.25, ∞"),
    "Senkrecht und waagrecht je Länge der Projektion statt je Länge des Stabs":
        (
            "In verticale e orizzontale per lunghezza di proiezione invece che per lunghezza di "
            "[Stab:sg]"),
    "Stab – mit 1 · EI und 1 · EA, zu ändern, wenn er gewählt ist":
        "[Stab:Sg] – con 1 · EI e 1 · EA, da modificare quando è selezionata",
    "Wo die Last steht: als Anteil der Stablänge ℓ ab ihrem Anfang, etwa 1/3":
        (
            "Dove si trova [Last:il]: come frazione della lunghezza ℓ [Stab:del] dal suo inizio, "
            "ad esempio 1/3"),
    "alle Lasten in diesem einen Zeichen, etwa F = q · L":
        "tutti [Last:i] in quest’unico simbolo, ad esempio F = q · L",
    "alle Steifigkeiten in diesem einen Zeichen, etwa EA = 1000 · EI/L²":
        "tutte [Steifigkeit:i] in quest’unico simbolo, ad esempio EA = 1000 · EI/L²",
    "das verschobene System, überhöht – je Stab der grösste Ausschlag":
        "il sistema spostato, amplificato – per [Stab:sg] [Verschiebung:il] massimo",
    (
        "die Bilder brauchen Zahlen: sie zeichnen mit L, EI und q gleich 1 und den Verhältnissen "
        "hier – auch wo die Formeln allgemein bleiben"):
        (
            "le figure hanno bisogno di numeri: sono tracciate con L, EI e q pari a 1 e i rapporti"
            " qui – anche dove le formule restano generali"),
    "die Lagerkräfte auf das Tragwerk, als Formel":
        "[Auflagerkraft:i] [Tragwerk:sul], come formula",
    (
        "die Zugseite: an einem neuen Stab unten, an einem senkrechten links – im Fenster des "
        "Stabs umzuschalten"):
        (
            "il lato teso: in basso su una nuova [Stab:sg], a sinistra su una verticale – da "
            "cambiare nella finestra [Stab:del]"),
    "in EI oder EA": "in EI o EA",
    "in q, F oder M": "in q, F o M",
    "je Länge der Projektion": "per lunghezza di proiezione",
    "je Stab der Verlauf als Formel, positiv auf der Seite der gestrichelten Faser":
        "l’andamento per [Stab:sg] come formula, positivo dal lato della fibra tratteggiata",
    (
        "je Stab die Verschiebung in x und z des Systems und die Verdrehung, als Formel – u_x und "
        "u_z quer zum Stab zu der Seite, in die ihre Achse zeigt"):
        (
            "per [Stab:sg] [Verschiebung:il] in x e z del sistema e [Verdrehung:il], come formula "
            "– u_x e u_z trasversali [Stab:al], verso il lato in cui punta il loro [Achse:sg]"),
    "jede Formel behält EI, EA, k, k_φ und q, F, M – bei grossen Systemen werden sie lang":
        "ogni formula mantiene EI, EA, k, k_φ e q, F, M – nei sistemi grandi diventano lunghe",
    (
        "wo ein grösster oder kleinster Wert liegt, als Vielfaches von L ab dem Anfang des Stabs –"
        " nur, wo sie nicht davon abhängt, wie die Zeichen zueinander stehen"):
        (
            "dove si trova un valore massimo o minimo, come multiplo di L dall’inizio [Stab:del] –"
            " solo dove la posizione non dipende da come i simboli stanno tra loro"),
    "x nach rechts, z nach oben, in Vielfachen von L":
        "x verso destra, z verso l’alto, in multipli di L",
    "{art} als Vielfaches von {zeichen}": "{art} come multiplo di {zeichen}",
    (
        "das verschobene System, überhöht – je Stab die grösste Durchbiegung gegenüber den "
        "Auflagern (SIA 262:2025, 4.4.3.1.1), kurzzeitig und ungerissen"):
        (
            "il sistema spostato, amplificato – per [Stab:sg] [Durchbiegung:il] massima dagli "
            "[Auflager:pl] (SIA 262:2025, 4.4.3.1.1), a breve termine e non fessurato"),
    (
        "das verschobene System, überhöht – je Stab die grössten Durchbiegungen f_y und f_z "
        "gegenüber den Auflagern, kurzzeitig und ungerissen"):
        (
            "il sistema spostato, amplificato – per [Stab:sg] [Durchbiegung:i] massime f_y e f_z "
            "dagli [Auflager:pl], a breve termine e non fessurato"),
    "kurzzeitig und ungerissen, mit dem eingesetzten E; beim Kragarm ist L die doppelte Länge":
        (
            "a breve termine e non fessurato, con l’E inserito; per [Kragarm:un] L è il doppio "
            "della lunghezza"),
    "{durchbiegung} gegenüber den Auflagern": "{durchbiegung} dagli [Auflager:pl]",
    "{groessen} in {einheit} gegenüber den Auflagern":
        "{groessen} in {einheit} dagli [Auflager:pl]",
    (
        "Aus {n} {n:Kombination|Kombinationen}. Werte aus verschiedenen Kombinationen wirken nicht"
        " gleichzeitig."):
        (
            "Da {n} {n:combinazione|combinazioni}. Valori di combinazioni diverse non agiscono "
            "contemporaneamente."),
    "Grösster Wert: {wert}, {stab} bei x = {x} m, aus «{fall}»":
        "Valore più grande: {wert}, {stab} a x = {x} m, da «{fall}»",
    "Kleinster Wert: {wert}, {stab} bei x = {x} m, aus «{fall}»":
        "Valore più piccolo: {wert}, {stab} a x = {x} m, da «{fall}»",
    "Im Bild je Wert der grösste Betrag.":
        "L’immagine mostra, per ogni valore, il più grande in valore assoluto.",
    "Keine Kombination dafür.": "Nessuna combinazione per questo.",
    "Noch keine Kombination gewählt.": "Nessuna combinazione ancora scelta.",
    "Unter «Statik-Analyse» die Kombinationen anklicken, die zählen.":
        "In «Analisi statica», cliccare sulle combinazioni che contano.",
    "aus «{fall}»": "da «{fall}»",
    "{name}, grösst": "{name}, massimo",
    "{name}, kleinst": "{name}, minimo",
    "{stab} bei x = {x} m, aus «{fall}»": "{stab} a x = {x} m, da «{fall}»",
    "{wert} aus «{fall}»": "{wert} da «{fall}»",
}
