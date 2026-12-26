"""
opencivil/projekt/beispiele_verbindung.py -- die Verbindungen des Prüfprojekts.

VERANTWORTUNG:
Die Verbindungen, die «Jeder Nachweis»
(:func:`opencivil.projekt.beispiele.jeder_nachweis`) einmal laut führt, und
aus denen die Sandbox ihre Beispiele lädt -- in einer eigenen Datei wie die
Stützmauern (:mod:`opencivil.projekt.beispiele_stuetzmauer`).
"""

from __future__ import annotations

from typing import Any, Dict, List

from opencivil.core.sprache import T
from opencivil.projekt.projekt import Projekt
from opencivil.projekt.verbindung import VerbindungEintrag
from opencivil.projekt.verbindung_frei import startknoten


def verbindungen(p: Projekt) -> None:
    """
    Was die Verbindung des Beispiels nie zeigt.

    Ein Nebenträger am Steg eines Hauptträgers, zwei Lochreihen
    nebeneinander, eigene Abstände, das Gelenk an der Naht. Ein Träger mit
    Zug, das Blech über der Mitte. Ein Träger am Steg einer Stütze unter
    Druck: das Knicken des Blechs ist nicht geprüft, und mit dem Gelenk in den
    Schrauben auch die Biegung im Steg der Stütze nicht. Ein
    Anschluss mit zu wenigen und zu dünnen Schrauben. Und einer, dessen
    Schrauben zu nah am Rand stehen. Danach die Stirnplatten
    (:func:`_stirnplatten`), ausgeklinkte Träger
    (:func:`_ausgeklinkte`), Winkelanschlüsse (:func:`_winkelanschluesse`), die
    Stäbe an Knotenblechen (:func:`_knotenbleche`), die Schlitzbleche
    (:func:`_schlitzbleche`), die Bleche aussen (:func:`_aussenbleche`), die
    Laschenstösse (:func:`_laschenstoesse`), die gekreuzten Hölzer
    (:func:`_gekreuzte`), die Druckstösse (:func:`_druckstoesse`), die Versätze
    (:func:`_versaetze`), die schrägen Schrauben (:func:`_vollgewinde`), die
    genagelten Lochbleche (:func:`_lochbleche`), die Stützenfüsse
    (:func:`_stuetzenfuesse`), die eingespannten (:func:`_einspannungen`), die
    Träger auf Beton (:func:`_stahlauflager`), die Konsolen (:func:`_konsolen`), die
    ausgeklinkten Auflager (:func:`_betonauflager`), die Ankerplatten (:func:`_ankerplatten`), die
    Köcher (:func:`_koecher`), die Stahlknoten (:func:`_stahlknoten`), die geschlitzten Rohre
    (:func:`_rohre`), der Fuss unter einem Stahlknoten (:func:`_fuss_mit_streben`) und die
    freien Knoten (:func:`_freie_knoten`).
    """
    haupt = p.verbindung(T("Nebenträger am Hauptträger"), traeger="IPE 360", tragend="IPE 500",
                         fahnenblech={"anschluss": "traegersteg", "gelenk": "naht", "t": 12.0,
                                      "g": 100.0, "lage": "eigene", "a_o": 50.0,
                                      "schrauben": {"spalten": "zwei", "reihen": 4,
                                                    "abstaende": "eigene", "p_1": 65.0,
                                                    "p_2": 70.0, "e_1": 35.0, "e_2": 45.0,
                                                    "e_T": 45.0}})
    haupt.kombination(T("Volle Last"), V=150.0)
    haupt.kombination(T("Bauzustand"), V=40.0)

    zug = p.verbindung(T("Träger mit Zug"), fahnenblech={
        "t": 12.0, "lage": "eigene", "a_o": 40.0, "schrauben": {"spalten": "zwei"}})
    zug.kombination(T("Volle Last"), V=80.0, N=50.0)

    druck = p.verbindung(T("Träger unter Druck"), traeger="IPE 240", tragend="HEB 260",
                         fahnenblech={"anschluss": "stuetzensteg", "gelenk": "schrauben",
                                      "schrauben": {"groesse": "M16", "reihen": 2,
                                                    "klasse": "10.9", "fuge": "schaft"}})
    druck.kombination(T("Mit Wind"), V=40.0, N=-20.0)

    schwach = p.verbindung(T("Zu schwacher Anschluss"),
                           fahnenblech={"t": 6.0, "a": 3.0,
                                        "schrauben": {"groesse": "M16", "klasse": "4.6",
                                                      "reihen": 2}})
    schwach.kombination(T("Volle Last"), V=120.0)

    eng = p.verbindung(T("Zu nah am Rand"),
                       fahnenblech={"schrauben": {"abstaende": "eigene", "e_2": 20.0}})
    eng.kombination(T("Volle Last"), V=60.0)
    _stirnplatten(p)
    _ausgeklinkte(p)
    _winkelanschluesse(p)
    _knotenbleche(p)
    _rahmenknoten(p)
    _traegerstoesse(p)
    _stuetzenstoesse(p)
    _schlitzbleche(p)
    _aussenbleche(p)
    fichte = p.holz("C24").kennung
    _laschenstoesse(p, fichte)
    _gekreuzte(p, fichte)
    _druckstoesse(p, fichte)
    _versaetze(p, fichte)
    _vollgewinde(p, fichte)
    eiche = p.holz("D30").kennung
    _lochbleche(p, eiche)
    _nagelstoesse(p, fichte, eiche)
    _balkenschuhe(p, fichte)
    _winkelverbinder(p, fichte, eiche)
    _stuetzenfuesse(p)
    _einspannungen(p)
    _stahlauflager(p)
    _holz_auf_beton(p, fichte)
    _fugen(p)
    _konsolen(p)
    _betonauflager(p)
    _ankerplatten(p)
    _koecher(p)
    _stahlknoten(p)
    _rohre(p)
    _fuss_mit_streben(p)
    _freie_knoten(p)


def _stirnplatten(p: Projekt) -> None:
    """
    Ein Nebenträger am Steg eines Hauptträgers, die Platte über der Mitte und
    dick, mit Druck, der den Steg quer biegt: das bleibt offen. Einer mit
    Druck und mit Zug am Flansch: nur der Zug bleibt offen. Einer mit zu
    dünner Platte und zu wenigen Schrauben. Und einer, dessen Schrauben so
    nah am Steg stehen, dass die Muttern keinen Platz haben.
    """
    neben = p.verbindung(T("Stirnplatte am Hauptträger"), art="stirnplatte", traeger="IPE 300",
                         tragend="IPE 500", stirnplatte={
                             "anschluss": "traegersteg", "lage": "eigene", "a_o": 35.0, "t": 15.0,
                             "a": 3.0, "schrauben": {"abstaende": "eigene", "w": 100.0, "p_1": 55.0,
                                                     "e_1": 35.0, "e_2": 35.0, "fuge": "schaft"}})
    neben.kombination(T("Volle Last"), V=110.0)
    neben.kombination(T("Mit Wind"), V=80.0, N=-25.0)

    zug = p.verbindung(T("Stirnplatte mit Zug"), art="stirnplatte", tragend="HEB 260")
    zug.kombination(T("Volle Last"), V=110.0, N=-30.0)
    zug.kombination(T("Mit Wind"), V=90.0, N=30.0)

    p.verbindung(T("Zu dünne Stirnplatte"), art="stirnplatte", stirnplatte={
        "t": 5.0, "a": 3.0, "schrauben": {"groesse": "M12", "klasse": "4.6", "reihen": 2}},
    ).kombination(T("Volle Last"), V=160.0)

    p.verbindung(T("Kein Platz für die Muttern"), art="stirnplatte", stirnplatte={
        "schrauben": {"w": 70.0}}).kombination(T("Volle Last"), V=60.0)


def _ausgeklinkte(p: Projekt) -> None:
    """
    Nebenträger, oben bündig mit dem Hauptträger: oben ausgeklinkt an einem
    Fahnenblech, beidseits an einer Stirnplatte, weil beide Träger gleich
    hoch sind. Und einer, dessen Ausklinkung nicht bis vor die Flansche des
    Hauptträgers reicht.
    """
    p.verbindung(T("Oben ausgeklinkt"), art="fahnenblech", tragend="IPE 360", fahnenblech={
        "anschluss": "traegersteg", "traegerende": {"ausklinkung": "oben", "l_A": 75.0}},
    ).kombination(T("Volle Last"), V=80.0)

    p.verbindung(T("Beidseits ausgeklinkt"), art="stirnplatte", tragend="IPE 300", stirnplatte={
        "anschluss": "traegersteg", "traegerende": {"ausklinkung": "beidseits", "l_A": 65.0}},
    ).kombination(T("Volle Last"), V=90.0)

    p.verbindung(T("Ausklinkung zu kurz"), art="fahnenblech", tragend="IPE 360", fahnenblech={
        "anschluss": "traegersteg", "traegerende": {"ausklinkung": "oben", "l_A": 50.0}},
    ).kombination(T("Volle Last"), V=80.0)


def _winkelanschluesse(p: Projekt) -> None:
    """
    Ein ausgeklinkter Nebenträger an zwei Winkeln, dazu mit Zug; einer an
    einem einzelnen Winkel, zu schwach; und Winkel, deren Muttern auf der
    Ausrundung sässen.
    """
    neben = p.verbindung(T("Nebenträger an zwei Winkeln"), art="winkelanschluss", tragend="IPE 360",
                         winkelanschluss={"anschluss": "traegersteg", "traegerende": {
                             "ausklinkung": "oben", "l_A": 75.0}})
    neben.kombination(T("Volle Last"), V=100.0)
    neben.kombination(T("Mit Wind"), V=60.0, N=15.0)

    p.verbindung(T("Zu schwacher Winkel"), art="winkelanschluss", winkelanschluss={
        "winkel": "L 90 x 90 x 8", "winkelzahl": "einer", "w_1": 50.0, "w_2": 50.0,
        "schrauben": {"groesse": "M16", "reihen": 2}},
    ).kombination(T("Volle Last"), V=150.0)

    p.verbindung(T("Muttern auf der Ausrundung"), art="winkelanschluss", winkelanschluss={
        "w_1": 40.0, "w_2": 35.0},
    ).kombination(T("Volle Last"), V=100.0)


def _knotenbleche(p: Projekt) -> None:
    """
    Zwei Winkel beidseits des Blechs, die Naht neben der Systemlinie. Ein
    ungleichschenkliger mit dem kürzeren Schenkel am Blech unter Druck, die
    Kraft auf den Schrauben: das Knicken des Blechs bleibt offen. Ein
    Flachstahl mit dicken Blechen zwischen dünnen Schrauben. Ein Winkel mit
    zu wenigen Schrauben, und einer, der an die Naht stösst.
    """
    zwei = p.verbindung(T("Zwei Winkel am Knotenblech"), art="knotenblech", knotenblech={
        "winkel": "L 100 x 100 x 10", "stabzahl": "zwei", "w": 55.0, "t": 15.0, "b_K": 180.0,
        "alpha": 60.0, "l_K": 320.0, "e_N": 20.0, "a": 6.0,
        "schrauben": {"groesse": "M24", "anzahl": 4}})
    zwei.kombination(T("Volle Last"), V=0.0, N=450.0)
    zwei.kombination(T("Bauzustand"), V=0.0, N=60.0)

    p.verbindung(T("Winkel unter Druck"), art="knotenblech", knotenblech={
        "winkel": "L 120 x 80 x 10", "schenkel": "kurz", "linie": "schrauben", "alpha": 90.0,
        "g": 20.0, "l_K": 200.0,
    }).kombination(T("Mit Wind"), V=0.0, N=-80.0)

    p.verbindung(T("Flachstahl am Knotenblech"), art="knotenblech", knotenblech={
        "stabform": "flachstahl", "b_s": 70.0, "t_s": 35.0, "t": 30.0, "a": 8.0,
        "schrauben": {"groesse": "M12", "anzahl": 3, "abstaende": "eigene", "p_1": 45.0,
                      "e_1": 30.0, "e_K": 30.0},
    }).kombination(T("Volle Last"), V=0.0, N=60.0)

    p.verbindung(T("Zu wenige Schrauben"), art="knotenblech", knotenblech={
        "a": 3.0, "schrauben": {"groesse": "M16", "klasse": "4.6", "anzahl": 2},
    }).kombination(T("Volle Last"), V=0.0, N=150.0)
    p.verbindung(T("Stab stösst an die Naht"), art="knotenblech",
                 knotenblech={"g": 20.0}).kombination(T("Volle Last"), V=0.0, N=80.0)


def _rahmenknoten(p: Projekt) -> None:
    """
    Eine Rahmenecke, die Stütze 20 mm über dem Träger zu Ende, mit Rippen und
    einem Stegblech, die Flansche durchgeschweisst. Ein hoher Träger, unter dem der Steg der
    Stütze ausweicht, einmal mit so viel Normalkraft, dass für das Moment nichts
    bleibt. Einer mit zwei Stegblechen und dünnen Rippen, mit Zug unten. Und
    einer, dessen Rippen zu breit sind.
    """
    ecke = p.verbindung(T("Rahmenecke mit Rippen"), art="rahmenknoten", rahmenknoten={
        "stuetzenende": "endet", "c_o": 20.0, "flanschnaht": "voll", "rippen": "beide",
        "verstaerkung": "ein_blech"})
    ecke.kombination(T("Volle Last"), N=-30.0, V=120.0, M=-90.0)
    ecke.kombination(T("Mit Wind"), N=20.0, V=40.0, M=35.0)
    ecke.kombination(T("Nur Normalkraft"), N=-50.0, V=0.0)

    hoch = p.verbindung(T("Hoher Träger ohne Rippen"), art="rahmenknoten", traeger="IPE 550", tragend="HEA 500",
                        rahmenknoten={"stuetzenende": "endet", "c_o": 10.0, "a": 6.0})
    hoch.kombination(T("Volle Last"), N=0.0, V=250.0, M=-220.0)
    hoch.kombination(T("Zu viel Zug"), N=1500.0, V=0.0, M=-20.0)

    p.verbindung(T("Zwei Stegbleche"), art="rahmenknoten", rahmenknoten={
        "rippen": "beide", "b_R": 60.0, "t_R": 6.0, "a_R": 3.0, "verstaerkung": "zwei_bleche", "t_S": 6.0,
        "a_S": 3.0}).kombination(T("Volle Last"), N=40.0, V=60.0, M=85.0)
    p.verbindung(T("Zu breite Rippen"), art="rahmenknoten", rahmenknoten={
        "rippen": "beide", "b_R": 110.0}).kombination(T("Volle Last"), V=60.0, M=-40.0)


def _schlitzbleche(p: Projekt) -> None:
    """
    Ein Balken, dessen Stabdübel über fast die ganze Höhe reichen: kein
    Querzug. Einer, wo sie nur unten sitzen -- der Querzug bleibt offen --,
    und derselbe mit einer Verstärkung. Drei Bleche mit eigener Teilung in
    feuchtem Holz, mit N, V und M, einmal stossartig. Zwei Bleche, zwischen
    denen das Holz so dünn ist, dass die Norm keine Formel gibt. Ein Zugstab
    mit zu wenigen Stabdübeln, und einer, wo sie zu nah am Hirnholz stehen.
    """
    balken = p.verbindung(T("Balken am Schlitzblech"), art="schlitzblech", schlitzblech={
        "b": 140.0, "h": 260.0, "stabduebel": {"reihen": 4, "spalten": 1}})
    balken.kombination(T("Volle Last"), V=12.0)

    unten = {"b": 140.0, "h": 400.0, "lage": "eigene", "a_o": 60.0,
             "stabduebel": {"reihen": 3, "spalten": 2}}
    p.verbindung(T("Balken ohne Verstärkung"), art="schlitzblech",
                 schlitzblech=unten).kombination(T("Volle Last"), V=15.0)
    p.verbindung(T("Balken mit Verstärkung"), art="schlitzblech", schlitzblech={
        **unten, "verstaerkung": "eigene", "R_90": 20.0,
        "datenblatt": T("Vollgewindeschrauben, Datenblatt des Herstellers"),
    }).kombination(T("Volle Last"), V=15.0)

    knoten = p.verbindung(T("Knoten mit drei Blechen"), art="schlitzblech", schlitzblech={
        "b": 240.0, "h": 480.0, "feuchteklasse": "2", "bleche": "3", "teilung": "eigene",
        "t_1": 30.0, "verstaerkung": "eigene", "R_90": 40.0,
        "stabduebel": {"groesse": "16", "reihen": 5, "spalten": 4, "f_uk": 510.0,
                       "abstaende": "eigene", "a_1": 120.0, "a_2": 70.0, "a_3": 120.0}})
    knoten.kombination(T("Volle Last"), N=300.0, V=30.0, M=5.0)
    knoten.kombination(T("Anprall"), N=-200.0, V=50.0, stossartig=True)

    p.verbindung(T("Ungleiche Teilung"), art="schlitzblech", schlitzblech={
        "b": 200.0, "bleche": "2", "teilung": "eigene", "t_1": 55.0,
    }).kombination(T("Volle Last"), V=0.0, N=150.0)

    p.verbindung(T("Zu wenige Stabdübel"), art="schlitzblech", schlitzblech={
        "stabduebel": {"reihen": 2, "spalten": 2}}).kombination(T("Volle Last"), V=0.0, N=100.0)
    p.verbindung(T("Zu nah am Hirnholz"), art="schlitzblech", schlitzblech={
        "stabduebel": {"abstaende": "eigene", "a_3": 50.0}},
                 ).kombination(T("Volle Last"), V=0.0, N=60.0)


def _aussenbleche(p: Projekt) -> None:
    """
    Ein Balken zwischen zwei Blechen, drei Bolzen übereinander: kein Querzug.
    Einer in feuchtem Holz, die Bolzen nur oben, mit einer Verstärkung. Und
    ein Stab, der für seine Bolzen zu schmal ist: das Holz reisst vorher aus.
    """
    p.verbindung(T("Balken zwischen zwei Blechen"), art="aussenbleche", aussenbleche={
        "h": 260.0, "bolzen": {"reihen": 3, "spalten": 1},
    }).kombination(T("Volle Last"), V=8.0)
    p.verbindung(T("Balken mit Bolzen im Freien"), art="aussenbleche", aussenbleche={
        "b": 160.0, "h": 400.0, "feuchteklasse": "2", "lage": "eigene", "a_o": 80.0,
        "verstaerkung": "eigene", "R_90": 25.0,
        "datenblatt": T("Vollgewindeschrauben, Datenblatt des Herstellers"),
        "bolzen": {"groesse": "M20", "klasse": "8.8", "spalten": 2, "abstaende": "eigene",
                   "a_1": 160.0, "a_2": 140.0, "a_3": 140.0},
    }).kombination(T("Volle Last"), V=12.0, N=20.0)
    p.verbindung(T("Zu schmales Holz"), art="aussenbleche", aussenbleche={
        "b": 80.0, "t": 5.0, "bolzen": {"groesse": "M20", "klasse": "8.8", "spalten": 2},
    }).kombination(T("Volle Last"), V=0.0, N=80.0)


def _laschenstoesse(p: Projekt, fichte: str) -> None:
    """
    Ein gestossener Balken mit drei Bolzen übereinander, die Laschen aus einem
    anderen Holz. Ein hoher Stoss, dessen Bolzen nur unten sitzen, mit
    Verstärkung. Und zu dünne Laschen: die Bolzen ziehen sie krumm.
    """
    p.verbindung(T("Gestossener Balken"), art="laschenstoss", holz_2=fichte, laschenstoss={
        "h": 260.0, "bolzen": {"reihen": 3, "spalten": 2},
    }).kombination(T("Volle Last"), V=4.0, M=3.0)
    p.verbindung(T("Stoss mit Verstärkung"), art="laschenstoss", holz_2=fichte, laschenstoss={
        "b": 160.0, "h": 400.0, "u": 5.0, "t_L": 80.0, "feuchteklasse": "2", "lage": "eigene",
        "a_o": 240.0, "verstaerkung": "eigene", "R_90": 20.0,
        "datenblatt": T("Vollgewindeschrauben, Datenblatt des Herstellers"),
        "bolzen": {"groesse": "M20", "klasse": "8.8", "spalten": 2},
    }).kombination(T("Volle Last"), V=5.0, N=-20.0)
    p.verbindung(T("Zu dünne Laschen"), art="laschenstoss", holz_2=fichte, laschenstoss={
        "t_L": 30.0}).kombination(T("Volle Last"), V=0.0, N=40.0)


def _gekreuzte(p: Projekt, fichte: str) -> None:
    """
    Eine Strebe unter Druck, neben einem Träger, unter 45°. Eine Zange mit
    einem einzelnen Bolzen als Gelenk, verstärkt. Und ein Stab, der an einem
    hohen Riegel zieht: ohne Verstärkung bleibt der Querzug offen.
    """
    p.verbindung(T("Strebe am Träger"), art="gekreuzt", holz=fichte, gekreuzt={
        "anordnung": "einzeln", "gamma": 45.0, "b": 100.0, "h": 240.0, "b_2": 140.0, "h_2": 300.0,
        "bolzen": {"groesse": "M16", "klasse": "8.8"},
    }).kombination(T("Volle Last"), V=0.0, N=-25.0)
    p.verbindung(T("Zange mit einem Bolzen"), art="gekreuzt", holz=fichte, holz_2=fichte, gekreuzt={
        "verstaerkung": "eigene", "R_90": 8.0,
        "datenblatt": T("Vollgewindeschrauben, Datenblatt des Herstellers"),
        "bolzen": {"groesse": "M16", "reihen": 1, "spalten": 1, "abstaende": "eigene", "a_3": 160.0},
    }).kombination(T("Volle Last"), V=0.0, N=10.0)
    p.verbindung(T("Stab am hohen Riegel"), art="gekreuzt", holz=fichte, gekreuzt={
        "anordnung": "mitte", "b": 120.0, "b_2": 80.0, "h_2": 400.0,
    }).kombination(T("Volle Last"), V=0.0, N=20.0)


def _druckstoesse(p: Projekt, fichte: str) -> None:
    """
    Eine Stütze am Ende ihrer Schwelle, überlastet, und mit Zug, der offen
    bleibt. Dieselbe mit dem Anhang C, wo sich das Holz eindrücken darf. Ein
    Träger auf einer schmalen Stütze, oben ausgeklinkt. Einer mit Verstärkung
    nach dem Anhang C, stossartig. Und eine Ausklinkung, die zu tief ist.
    """
    ende = p.verbindung(T("Stütze am Ende der Schwelle"), art="schwelle", holz=fichte, holz_2=fichte,
                        schwelle={"v_l": 0.0})
    ende.kombination(T("Volle Last"), V=0.0, N=-45.0)
    ende.kombination(T("Wind hebt ab"), V=0.0, N=5.0)
    p.verbindung(T("Schwelle, die sich eindrücken darf"), art="schwelle", holz=fichte, holz_2=fichte,
                 schwelle={"verfahren": "anhang_c", "eindrueckung": "groesser", "v_l": 20.0},
                 ).kombination(T("Volle Last"), V=0.0, N=-45.0)
    p.verbindung(T("Träger auf einer Stütze"), art="holzauflager", holz=fichte, holz_2=fichte,
                 holzauflager={"unterlage": "stuetze", "b_S": 120.0, "ausklinkung": "oben",
                               "ue": 100.0}).kombination(T("Volle Last"), V=20.0)
    p.verbindung(T("Verstärkte Ausklinkung"), art="holzauflager", holz=fichte, holz_2=fichte,
                 holzauflager={"ausklinkung": "unten", "dh": 80.0, "verstaerkung": "eigene",
                               "R_90": 12.0, "verfahren": "anhang_c",
                               "datenblatt": T("Vollgewindeschrauben, Datenblatt des Herstellers")},
                 ).kombination(T("Anprall"), V=25.0, stossartig=True)
    p.verbindung(T("Zu tiefe Ausklinkung"), art="holzauflager", holz=fichte, holz_2=fichte,
                 holzauflager={"ausklinkung": "unten", "dh": 130.0},
                 ).kombination(T("Volle Last"), V=10.0)


def _versaetze(p: Projekt, fichte: str) -> None:
    """
    Ein doppelter Versatz im Freien, der auch Anprall und Zug bekommt: der Zug
    bleibt offen. Einer mit zu kurzem Vorholz. Und einer, der tiefer
    eingeschnitten ist als erlaubt.
    """
    doppelt = p.verbindung(T("Doppelter Versatz"), art="versatz", holz=fichte, holz_2=fichte,
                           versatz={"versatz": "doppelt", "feuchteklasse": "2"})
    doppelt.kombination(T("Volle Last"), V=0.0, N=-40.0)
    doppelt.kombination(T("Anprall"), V=0.0, N=-55.0, stossartig=True)
    doppelt.kombination(T("Wind hebt ab"), V=0.0, N=5.0)
    p.verbindung(T("Zu kurzes Vorholz"), art="versatz", holz=fichte, holz_2=fichte,
                 versatz={"a_v": 150.0}).kombination(T("Volle Last"), V=0.0, N=-35.0)
    p.verbindung(T("Zu tiefer Versatz"), art="versatz", holz=fichte, holz_2=fichte,
                 versatz={"beta": 60.0}).kombination(T("Volle Last"), V=0.0, N=-20.0)


def _vollgewinde(p: Projekt, fichte: str) -> None:
    """
    Gekreuzte Schrauben nur nach der Norm, auch mit Zug: Reissen und Knicken
    bleiben offen. Schrauben, die alle ziehen, unter einer Last, die auch
    abhebt. Kurze in einem hohen Träger, der verstärkt ist und reisst, wo er es
    nicht ist. Und zu flache, die zu nah am Hirnholz halten.
    """
    norm = p.verbindung(T("Schräge Schrauben nach Norm"), art="vollgewinde", holz=fichte, holz_2=fichte)
    norm.kombination(T("Volle Last"), V=6.0)
    norm.kombination(T("Mit Wind"), V=4.0, N=3.0)
    zug = p.verbindung(T("Schrauben nur auf Zug"), art="vollgewinde", holz=fichte, holz_2=fichte, vollgewinde={
        "stellung": "zug", "alpha": 45.0, "l_1": 120.0, "l_2": 120.0, "spalten": 2, "a_y": 60.0,
        "produkt": "datenblatt", "datenblatt": T("angenommen, für das Beispiel")})
    zug.kombination(T("Volle Last"), V=8.0)
    zug.kombination(T("Wind hebt ab"), V=-2.0)
    hoch = {"h": 400.0, "h_2": 440.0, "alpha": 45.0, "l_1": 160.0, "l_2": 160.0, "b_2": 160.0}
    p.verbindung(T("Kurze Schrauben im hohen Träger"), art="vollgewinde", holz=fichte, holz_2=fichte,
                 vollgewinde={**hoch, "produkt": "datenblatt"}).kombination(T("Volle Last"), V=6.0)
    p.verbindung(T("Verstärkter hoher Träger"), art="vollgewinde", holz=fichte, holz_2=fichte, vollgewinde={
        **hoch, "produkt": "datenblatt", "verstaerkung": "eigene", "R_90": 8.0,
        "datenblatt": T("angenommen, für das Beispiel")}).kombination(T("Anprall"), V=9.0, stossartig=True)
    p.verbindung(T("Gewinde zu nah am Hirnholz"), art="vollgewinde", holz=fichte, holz_2=fichte, vollgewinde={
        "alpha": 45.0, "l_1": 120.0, "l_2": 120.0}).kombination(T("Volle Last"), V=6.0)


def _lochbleche(p: Projekt, eiche: str) -> None:
    """
    Ein Balken zwischen Lochblechen, deren Nägel fast bis zum Rand reichen.
    Derselbe in Eiche: ohne Vorbohrung geht es nicht, vorgebohrt schon. Und
    kurze Nägel in einem dünnen Blech unter Zug, schräg belastet.
    """
    p.verbindung(T("Balken mit Lochblechen"), art="lochblech", lochblech={
        "h": 240.0, "naegel": {"reihen": 9, "spalten": 3},
    }).kombination(T("Volle Last"), V=10.0)
    p.verbindung(T("Eiche ohne Vorbohrung"), art="lochblech", holz=eiche).kombination(
        T("Volle Last"), V=0.0, N=20.0)
    p.verbindung(T("Eiche, vorgebohrt"), art="lochblech", holz=eiche, lochblech={
        "h": 260.0, "t": 3.0, "d_0": 7.0, "e_x": 15.0, "e_z": 15.0,
        "naegel": {"groesse": "6", "l": 80.0, "bohrung": "mit", "spalten": 3},
    }).kombination(T("Volle Last"), V=4.0, N=10.0)
    p.verbindung(T("Kurze Nägel"), art="lochblech", lochblech={
        "t": 1.5, "feuchteklasse": "2",
        "naegel": {"l": 35.0, "reihen": 4, "spalten": 3, "abstaende": "eigene", "a_1": 60.0,
                   "a_2": 30.0, "a_3": 80.0},
    }).kombination(T("Volle Last"), V=2.0, N=8.0)


def _nagelstoesse(p: Projekt, fichte: str, eiche: str) -> None:
    """
    Ein gestossener Balken, dessen Nägel fast über die ganze Höhe reichen. Ein
    Zugstab aus Eiche, vorgebohrt, mit Rillennägeln in feuchtem Holz. Laschen,
    die dünner sind als 9 Durchmesser: die Nägel tragen weniger. Und eine
    unter der Mindestdicke: so geht es nicht.
    """
    p.verbindung(T("Genagelter Balkenstoss"), art="nagelstoss", holz_2=fichte, nagelstoss={
        "h": 240.0, "naegel": {"reihen": 9, "spalten": 4},
    }).kombination(T("Volle Last"), V=4.0, M=1.5)
    p.verbindung(T("Eiche mit Rillennägeln"), art="nagelstoss", holz=eiche, holz_2=eiche, nagelstoss={
        "h": 180.0, "feuchteklasse": "2", "t_L": 50.0,
        "naegel": {"art": "rillen", "groesse": "5.5", "l": 110.0, "bohrung": "mit", "reihen": 5},
    }).kombination(T("Volle Last"), V=0.0, N=25.0)
    p.verbindung(T("Dünne Laschen"), art="nagelstoss", holz_2=fichte, nagelstoss={
        "t_L": 30.0, "naegel": {"l": 90.0, "abstaende": "eigene", "reihen": 5, "a_1": 50.0,
                                "a_2": 25.0, "a_3": 80.0},
    }).kombination(T("Volle Last"), V=1.0, N=-20.0)
    p.verbindung(T("Laschen zu dünn für die Nägel"), art="nagelstoss", holz_2=fichte, nagelstoss={
        "t_L": 24.0}).kombination(T("Volle Last"), V=0.0, N=20.0)


def _balkenschuhe(p: Projekt, fichte: str) -> None:
    """
    Ein Schuh unter einer Last, die einmal abhebt und einmal auch zieht. Ein
    niedriger, dessen Nägel tief sitzen: der Hauptträger reisst auf, bis er
    verstärkt ist. Einer ohne Datenblatt. Und ein Nebenträger, der unter den
    Hauptträger reicht.
    """
    quelle = T("angenommen, für das Beispiel")
    schuh = p.verbindung(T("Schuh mit Wind"), art="balkenschuh", holz=fichte, holz_2=fichte, balkenschuh={
        "verstaerkung": "eigene", "R_90": 5.0, "R_auf": 9.0, "R_N": 6.0, "datenblatt": quelle})
    schuh.kombination(T("Volle Last"), V=6.0, N=1.0)
    schuh.kombination(T("Wind hebt ab"), V=-2.0)
    schuh.kombination(T("Mit Druck"), V=5.0, N=-8.0)
    niedrig = {"h_S": 100.0, "z_o": 80.0, "wert": "bemessung", "R_ab": 11.0, "datenblatt": quelle}
    p.verbindung(T("Niedriger Schuh"), art="balkenschuh", holz=fichte, holz_2=fichte,
                 balkenschuh=niedrig).kombination(T("Volle Last"), V=6.0)
    p.verbindung(T("Niedriger Schuh, verstärkt"), art="balkenschuh", holz=fichte, holz_2=fichte, balkenschuh={
        **niedrig, "verstaerkung": "eigene", "R_90": 5.0}).kombination(T("Volle Last"), V=6.0)
    p.verbindung(T("Schuh ohne Datenblatt"), art="balkenschuh", holz=fichte, holz_2=fichte).kombination(
        T("Volle Last"), V=6.0)
    p.verbindung(T("Nebenträger zu tief"), art="balkenschuh", holz=fichte, holz_2=fichte, balkenschuh={
        "o": 60.0}).kombination(T("Volle Last"), V=6.0)


def _winkelverbinder(p: Projekt, fichte: str, eiche: str) -> None:
    """
    Zwei Winkel, die Abheben und Schub zugleich halten. Einer allein, ohne
    Verstärkung. Zwei, die längs nichts halten. Und Nägel, die unten aus dem
    Holz schauen.
    """
    quelle = T("angenommen, für das Beispiel")
    dach = p.verbindung(T("Balken auf Eiche"), art="winkelverbinder", holz=fichte, holz_2=eiche, winkelverbinder={
        "wert": "bemessung", "R_auf": 4.0, "R_H": 3.0, "verstaerkung": "eigene", "R_90": 6.0,
        "datenblatt": quelle})
    dach.kombination(T("Volle Last"), V=20.0)
    dach.kombination(T("Wind hebt ab"), V=-5.0, N=-1.5)
    p.verbindung(T("Ein einzelner Winkel"), art="winkelverbinder", holz=fichte, holz_2=fichte, winkelverbinder={
        "anzahl": "1", "datenblatt": quelle}).kombination(T("Wind hebt ab"), V=-3.0)
    p.verbindung(T("Winkel ohne Halt längs"), art="winkelverbinder", holz=fichte, holz_2=fichte, winkelverbinder={
        "R_H": 0.0, "datenblatt": quelle}).kombination(T("Mit Wind"), V=6.0, N=1.0)
    p.verbindung(T("Zu lange Nägel"), art="winkelverbinder", holz=fichte, holz_2=fichte, winkelverbinder={
        "h_2": 50.0}).kombination(T("Volle Last"), V=6.0)


def _stuetzenfuesse(p: Projekt) -> None:
    """
    Eine Knagge längs des Stegs, und mit dem kleinsten Druck bräuchte es
    Anker. Eine Stütze, die über Kontakt trägt, die Knagge längs der
    Flansche, auf einem schmalen Sockel, die Fuge zu dick. Eine zu dünne
    Platte ohne genug Reibung. Zug im Fuss, der offen bleibt. Und eine
    Platte, die für ihr Profil zu klein ist.
    """
    knagge = p.verbindung(T("Stützenfuss mit Knagge"), art="stuetzenfuss",
                          stuetzenfuss={"schub": "knagge", "a": 6.0})
    knagge.kombination(T("Volle Last"), N=-900.0, V=55.0)
    knagge.kombination(T("Wenig Druck"), N=-40.0, V=55.0)

    kontakt = p.verbindung(T("Stützenfuss über Kontakt"), art="stuetzenfuss", stuetzenfuss={
        "stuetze": "HEA 240", "druckweg": "kontakt", "richtung": "flansch", "schub": "knagge",
        "h_p": 320.0, "b_p": 320.0, "t": 30.0, "L": 500.0, "B": 450.0, "H": 800.0, "t_m": 50.0,
        "knagge": "HEB 120", "l_K": 170.0})
    kontakt.kombination(T("Mit Wind"), N=-1000.0, V=60.0)

    schwach = p.verbindung(T("Zu dünne Fussplatte"), art="stuetzenfuss",
                           stuetzenfuss={"t": 12.0, "a": 4.0, "f_ckm": 25.0})
    schwach.kombination(T("Volle Last"), N=-1000.0, V=220.0)

    p.verbindung(T("Stützenfuss mit Zug"), art="stuetzenfuss",
                 stuetzenfuss={"schub": "knagge"}).kombination(T("Wind hebt ab"), N=60.0, V=30.0)
    p.verbindung(T("Zu kleine Fussplatte"), art="stuetzenfuss",
                 stuetzenfuss={"b_p": 200.0}).kombination(T("Volle Last"), N=-500.0, V=20.0)


def _einspannungen(p: Projekt) -> None:
    """
    Eine Einspannung mit Knagge und Ankern nach Datenblatt, in jedem Zustand:
    beide Flansche drücken, einer drückt, die ganze Platte hebt ab. Eine mit
    Ankerschrauben, deren Halt im Beton offen bleibt. Eine mit zu dünner Platte
    und zu kurzen Stäben, die weit neben der Bewehrung liegen. Und eine, deren
    Anker am Flansch keinen Platz haben.
    """
    produkt = p.verbindung(T("Einspannung mit Knagge"), art="einspannung", einspannung={
        "schub": "knagge", "verankerung": "produkt", "N_A": 90.0, "groesse": "M24", "t": 35.0,
        "datenblatt": T("Ankerbolzen, Datenblatt des Herstellers")})
    produkt.kombination(T("Volle Last"), N=-700.0, V=35.0, M=25.0)
    produkt.kombination(T("Mit Wind"), N=-250.0, V=45.0, M=45.0)
    produkt.kombination(T("Wind hebt ab"), N=120.0, V=10.0, M=5.0)

    p.verbindung(T("Einspannung mit Ankerschrauben"), art="einspannung", einspannung={
        "verankerung": "kopf", "a": 8.0}).kombination(T("Mit Wind"), N=-300.0, V=30.0, M=60.0)
    p.verbindung(T("Zu dünne Platte und zu kurze Anker"), art="einspannung", einspannung={
        "t": 15.0, "l_v": 600.0, "s_A": 60.0}).kombination(T("Mit Wind"), N=-100.0, V=15.0, M=35.0)
    p.verbindung(T("Kein Platz für die Anker"), art="einspannung", einspannung={
        "h_p": 300.0}).kombination(T("Mit Wind"), N=-200.0, V=20.0, M=30.0)


def _holz_auf_beton(p: Projekt, fichte: str) -> None:
    """
    Eine Holzstütze durch Reibung, die ein Wind abhebt: der Zug bleibt offen.
    Eine schwere auf dünner Platte und schwachem Mörtel: zu schwach. Eine, deren
    Platte zu klein ist. Eine Schwelle durch Reibung; und eine mit Ankern, die
    auch Zug halten.
    """
    pfosten = p.verbindung(T("Holzstütze durch Reibung"), art="holzstuetze", holz=fichte)
    pfosten.kombination(T("Volle Last"), N=-100.0, V=8.0)
    pfosten.kombination(T("Wind hebt ab"), N=5.0, V=3.0)
    p.verbindung(T("Dünne Platte unter der Holzstütze"), art="holzstuetze", holz=fichte, holzstuetze={
        "b_p": 260.0, "h_p": 260.0, "t": 5.0, "f_ckm": 20.0, "B": 260.0, "L": 260.0,
    }).kombination(T("Volle Last"), N=-260.0, V=0.0)
    p.verbindung(T("Zu kleine Platte unter der Holzstütze"), art="holzstuetze", holz=fichte,
                 holzstuetze={"b_p": 120.0}).kombination(T("Volle Last"), N=-50.0)
    p.verbindung(T("Schwelle durch Reibung"), art="schwellebeton", holz=fichte).kombination(
        T("Volle Last"), N=-90.0, V=12.0)
    anker = p.verbindung(T("Schwelle mit Ankern"), art="schwellebeton", holz=fichte, schwellebeton={
        "halt": "produkt", "V_R": 8.0, "Z_R": 12.0, "datenblatt": T("angenommen, für das Beispiel")})
    anker.kombination(T("Volle Last"), N=-60.0, V=9.0)
    anker.kombination(T("Wind hebt ab"), N=8.0, V=4.0)


def _stahlauflager(p: Projekt) -> None:
    """
    Ein HEB 300, den der Wind anhebt und längs schiebt. Ein hoher Träger auf
    einer kleinen Platte am Rand: weder Mörtel noch Steg genügen, und die Fuge
    ist zu dick. Und eine Platte, die hinten über die Wand vorsteht.
    """
    wind = p.verbindung(T("Schwerer Träger auf der Wand"), art="stahlauflager", traeger="HEB 300",
                        stahlauflager={"l_p": 200.0, "b_p": 300.0, "t": 40.0, "a_R": 25.0, "ue": 20.0, "d": 300.0})
    wind.kombination(T("Volle Last"), V=400.0, N=-30.0)
    wind.kombination(T("Wind hebt ab"), V=-10.0, N=20.0)
    p.verbindung(T("Kleine Lagerplatte am Rand"), art="stahlauflager", traeger="IPE 500", stahlauflager={
        "l_p": 100.0, "t": 15.0, "a_R": 0.0}).kombination(T("Volle Last"), V=500.0)
    p.verbindung(T("Lagerplatte über der Wand"), art="stahlauflager",
                 stahlauflager={"a_R": 120.0}).kombination(T("Volle Last"), V=80.0)


def _fugen(p: Projekt) -> None:
    """
    Eine raue Betonierfuge mit Stäben, unter Druck und unter Zug. Eine ohne
    Stäbe: der Druck hilft, Zug öffnet sie. Eine Wand, deren Fuge in jedem
    Zustand ist: ganz gedrückt, zum Teil, offen. Eine mit den Stäben in der
    Mitte und zu kurzen Längen. Und eine, in der sie keinen Platz haben.
    """
    rau = p.verbindung(T("Raue Betonierfuge"), art="betonierfuge",
                       betonierfuge={"flaeche": "rau", "d": 400.0, "D": 16.0, "l_u": 600.0, "l_o": 600.0})
    rau.kombination(T("Volle Last"), N=-300.0, V=600.0)
    rau.kombination(T("Wind hebt ab"), N=100.0, V=250.0)

    ohne = p.verbindung(T("Fuge ohne Stäbe"), art="betonierfuge", betonierfuge={"bewehrt": False})
    ohne.kombination(T("Volle Last"), N=-200.0, V=120.0)
    ohne.kombination(T("Wind hebt ab"), N=10.0, V=20.0)

    wand = p.verbindung(T("Wand mit Erddruck"), art="bewehrungsanschluss",
                        bewehrungsanschluss={"d": 300.0, "D": 16.0, "l_u": 400.0, "l_o": 900.0, "H": 600.0,
                                             "flaeche": "rau"})
    wand.kombination(T("Volle Last"), N=-400.0, V=60.0, M=20.0)
    wand.kombination(T("Mit Erddruck"), N=-120.0, V=110.0, M=85.0)
    wand.kombination(T("Wind hebt ab"), N=150.0, V=20.0, M=5.0)

    p.verbindung(T("Zu kurze Anschlussstäbe"), art="bewehrungsanschluss",
                 bewehrungsanschluss={"lage": "mitte", "ende": "gerade", "l_u": 250.0, "l_o": 300.0, "plastisch": False,
                                      "flaeche": "sehr_glatt"}).kombination(T("Volle Last"), N=-50.0, V=90.0, M=20.0)
    p.verbindung(T("Kein Platz für die Stäbe"), art="bewehrungsanschluss",
                 bewehrungsanschluss={"d": 80.0}).kombination(T("Volle Last"), N=-50.0, V=10.0, M=2.0)


def _traegerstoesse(p: Projekt) -> None:
    """
    Ein HEB 300 mit Laschen aussen und innen: unter dem vollen Moment reissen die am Steg,
    unter reiner Normalkraft hält er. Ein IPE 500, dessen Flansche das ganze Moment
    tragen und an den Löchern reissen. Und einer, dessen Laschen nicht zwischen
    die Ausrundungen passen.
    """
    beidseits = p.verbindung(T("Trägerstoss, Laschen aussen und innen"), art="traegerstoss", traeger="HEB 300",
                             traegerstoss={"laschen": "beidseits", "n_f": 4, "p_z": 60.0, "w": 150.0, "t_L": 12.0,
                                           "b_L": 300.0, "t_I": 14.0, "b_I": 110.0, "t_S": 10.0})
    beidseits.kombination(T("Volle Last"), N=-100.0, V=240.0, M=330.0)
    beidseits.kombination(T("Nur Normalkraft"), N=-1200.0, V=0.0)
    beidseits.kombination(T("Mit Wind"), N=900.0, V=20.0, M=-30.0)

    p.verbindung(T("Trägerstoss, nur die Flansche tragen M"), art="traegerstoss", traeger="IPE 500", traegerstoss={
        "momentweg": "flansche", "groesse": "M20", "klasse": "10.9", "fuge": "schaft", "n_f": 8, "n_w": 5, "m_w": 1,
        "abstaende": "eigene", "p_1": 65.0, "e_1": 45.0, "p_z": 80.0, "w": 110.0, "g": 5.0, "t_L": 20.0,
        "b_L": 200.0}).kombination(T("Volle Last"), V=250.0, M=350.0)
    p.verbindung(T("Trägerstoss, zu hohe Laschen"), art="traegerstoss", traegerstoss={
        "n_w": 4}).kombination(T("Volle Last"), V=60.0, M=40.0)


def _stuetzenstoesse(p: Projekt) -> None:
    """Eine Stütze, deren Druck ganz durch die Laschen soll, und eine, die in der Fuge zu viel Druck hat."""
    p.verbindung(T("Stützenstoss, Druck durch die Laschen"), art="stuetzenstoss", stuetzenstoss={
        "druckweg": "laschen", "n_f": 4, "g": 10.0}).kombination(T("Volle Last"), N=-1900.0, V=30.0, M=20.0)
    p.verbindung(T("Stützenstoss mit viel Druck"), art="stuetzenstoss").kombination(
        T("Volle Last"), N=-2800.0, V=10.0, M=5.0)


def _konsolen(p: Projekt) -> None:
    """
    Eine hohe Konsole mit geraden Stäben, die der Wind anhebt und an der er allein
    zieht. Eine, an der alles zu schwach ist und die Last weit vorn steht. Eine so
    niedrige, dass die Strebe kein Gleichgewicht findet. Und eine, deren Last vor ihr steht.
    """
    hoch = p.verbindung(T("Hohe Konsole, gerade Stäbe"), art="konsole", konsole={
        "l_K": 600.0, "h": 700.0, "h_v": 700.0, "b": 400.0, "h_S": 800.0, "a_c": 200.0, "l_P": 200.0, "b_P": 300.0, "n": 5,
        "D": 16.0, "l_S": 750.0, "ende": "gerade"})
    hoch.kombination(T("Volle Last"), V=420.0, N=-60.0)
    hoch.kombination(T("Wind hebt ab"), V=-15.0, N=20.0)
    hoch.kombination(T("Nur Wind"), V=0.0, N=25.0)
    schwach = p.verbindung(T("Zu schwache Konsole"), art="konsole", konsole={
        "l_K": 450.0, "a_c": 350.0, "l_P": 100.0, "b_P": 120.0, "n": 8, "D": 12.0, "c": 40.0, "h_v": 150.0, "l_S": 200.0})
    schwach.kombination(T("Volle Last"), V=260.0, N=80.0)
    p.verbindung(T("Zu niedrige Konsole"), art="konsole", konsole={
        "h": 200.0, "h_v": 200.0}).kombination(T("Volle Last"), V=300.0)
    p.verbindung(T("Last vor der Konsole"), art="konsole", konsole={
        "a_c": 260.0}).kombination(T("Volle Last"), V=100.0)


def _betonauflager(p: Projekt) -> None:
    """
    Ein hoher Träger, den der Wind auch anhebt; seine geraden Stäbe reichen unten nicht. Einer, an dem alles
    zu schwach ist. Eine Nase, die für ihre Strebe zu lang ist. Und eine, deren Zugband schon in den Bügeln endet.
    """
    hoch = p.verbindung(T("Hoher Träger, gerade Stäbe"), art="betonauflager", betonauflager={
        "h_T": 1200.0, "b": 400.0, "h": 600.0, "l_K": 700.0, "a_c": 150.0, "l_P": 200.0, "b_P": 300.0, "n": 5, "D": 16.0,
        "l_S": 1200.0, "ende": "gerade", "n_h": 6, "D_h": 12.0, "n_u": 5, "D_u": 20.0, "ende_unten": "gerade", "e_1": 45.0, "s_h": 100.0})
    hoch.kombination(T("Volle Last"), V=420.0, N=-60.0)
    hoch.kombination(T("Wind hebt ab"), V=-15.0, N=20.0)
    schwach = p.verbindung(T("Zu schwache Nase"), art="betonauflager", betonauflager={
        "n": 9, "D": 10.0, "l_K": 160.0, "b_P": 100.0, "n_h": 2, "D_h": 8.0, "n_u": 2, "D_u": 12.0, "l_S": 200.0})
    schwach.kombination(T("Volle Last"), V=200.0, N=60.0)
    p.verbindung(T("Zu lange Nase"), art="betonauflager", betonauflager={
        "l_K": 500.0, "a_c": 400.0}).kombination(T("Volle Last"), V=120.0)
    p.verbindung(T("Zugband endet in den Bügeln"), art="betonauflager", betonauflager={
        "l_S": 200.0}).kombination(T("Volle Last"), V=100.0)


def _ankerplatten(p: Projekt) -> None:
    """
    Eine grosse mit drei Bolzen nebeneinander, unter allem, was vorkommt. Eine in einer schmalen
    Stütze, wo die Kanten zu nahe sind. Eine mit Köpfen dicht am Rand. Eine, unter der der
    Druck keinen Platz hat. Und eine, deren Bolzen durch die Wand reichen.
    """
    gross = p.verbindung(T("Grosse Ankerplatte"), art="ankerplatte", ankerplatte={
        "h_B": 360.0, "t_B": 15.0, "a": 6.0, "h_P": 420.0, "b_P": 320.0, "t_P": 30.0, "n": 3, "g": 110.0, "p": 300.0,
        "h_D": 200.0, "d_W": 300.0, "zustand": "ungerissen"})
    gross.kombination(T("Volle Last"), V=130.0, N=40.0)
    gross.kombination(T("Nur Zug"), V=0.0, N=120.0)
    gross.kombination(T("Viel Zug"), V=20.0, N=120.0)
    gross.kombination(T("Druck"), V=60.0, N=-200.0)
    gross.kombination(T("Nach oben"), V=-60.0)
    p.verbindung(T("Ankerplatte in der Stütze"), art="ankerplatte", ankerplatte={
        "c_s": 90.0, "c_u": 400.0, "d_W": 300.0, "d_B": 16.0, "d_K": 32.0, "k_K": 8.0, "h_D": 100.0}).kombination(
        T("Volle Last"), V=60.0, N=15.0)
    p.verbindung(T("Köpfe am Rand"), art="ankerplatte", ankerplatte={
        "c_s": 60.0}).kombination(T("Volle Last"), V=40.0, N=10.0)
    p.verbindung(T("Zu weit vor der Platte"), art="ankerplatte", ankerplatte={
        "e": 500.0, "t_P": 10.0}).kombination(T("Volle Last"), V=150.0)
    p.verbindung(T("Bolzen durch die Wand"), art="ankerplatte", ankerplatte={
        "d_W": 160.0}).kombination(T("Volle Last"), V=40.0)


def _koecher(p: Projekt) -> None:
    """
    Einer mit rauer Schalung, unter allem, was vorkommt, auch einer Stütze, die nach oben
    zieht. Einer, in dem die Stütze zu wenig tief steckt und die Wände zu schwach sind. Und
    einer, in dessen Wänden die Stäbe keinen Platz haben.
    """
    rau = p.verbindung(T("Köcher mit rauen Flächen"), art="koecher", koecher={"schalung": "rau", "t": 750.0})
    rau.kombination(T("Volle Last"), V=30.0, N=-600.0, M=150.0)
    rau.kombination(T("Nur Druck"), N=-1200.0)
    rau.kombination(T("Wind ohne Last"), V=-20.0, M=-60.0)
    rau.kombination(T("Wind hebt ab"), V=20.0, N=40.0, M=60.0)
    p.verbindung(T("Zu knapper Köcher"), art="koecher", koecher={
        "t": 500.0, "d_w": 150.0, "n_o": 5, "n_u": 2, "D_r": 12.0, "n_v": 4, "D_v": 12.0}).kombination(
        T("Volle Last"), V=60.0, N=-300.0, M=180.0)
    p.verbindung(T("Zu dünne Wände"), art="koecher", koecher={"d_w": 100.0}).kombination(
        T("Volle Last"), V=30.0, N=-600.0, M=150.0)


def _stahlknoten(p: Projekt) -> None:
    """
    Eine Stütze, die weitergeht: links und rechts derselbe biegesteife Träger, vorn und
    hinten derselbe an einer Stirnplatte, mit denselben Schrauben, und darunter vorn eine
    Strebe. Eine, die am Knoten endet, mit einem Träger und einer Strebe. Eine zu dünne. Einer, in dem
    sich zwei überdecken, und einer, dem ein Anschluss fehlt.
    """
    rahmen = p.verbindung(T("Riegel, beidseits"), art="rahmenknoten", tragend="HEB 240", rahmenknoten={
        "rippen": "beide", "b_R": 110.0, "t_R": 12.0})
    platte = p.verbindung(T("Querträger, vorn und hinten"), art="stirnplatte", traeger="IPE 160", tragend="HEB 240",
                          stirnplatte={"anschluss": "stuetzensteg", "schrauben": {
                              "groesse": "M12", "reihen": 2, "abstaende": "eigene", "w": 80.0, "p_1": 50.0, "e_1": 30.0,
                              "e_2": 25.0}})
    strebe = p.verbindung(T("Strebe unter dem Riegel"), art="knotenblech")
    for name, r, q, s in ((T("Volle Last"), (90.0, 0.0, -80.0), (30.0, 0.0), 60.0),
                          (T("Mit Wind"), (60.0, -20.0, 50.0), (20.0, 0.0), -30.0)):
        rahmen.kombination(name, V=r[0], N=r[1], M=r[2])
        platte.kombination(name, V=q[0], N=q[1])
        strebe.kombination(name, V=0.0, N=s)
    kreuzung = p.verbindung(T("Kreuzung mit fünf Anschlüssen"), art="stahlknoten", tragend="HEB 240", stahlknoten={
        "anschluesse": [{"verbindung": rahmen.kennung, "seite": "links"},
                        {"verbindung": rahmen.kennung, "seite": "rechts"},
                        {"verbindung": platte.kennung, "seite": "vorn"},
                        {"verbindung": platte.kennung, "seite": "hinten"},
                        {"verbindung": strebe.kennung, "seite": "vorn", "z": -420.0}]})
    kreuzung.kombination(T("Volle Last"), V=0.0, N=-900.0)
    kreuzung.kombination(T("Mit Wind"), V=25.0, N=-600.0, M=30.0)

    ecke = p.verbindung(T("Riegel am Stützenkopf"), art="rahmenknoten", rahmenknoten={"stuetzenende": "endet"})
    ecke.kombination(T("Volle Last"), V=60.0, M=-45.0)
    zug = p.verbindung(T("Zugstab am Stützenkopf"), art="knotenblech")
    zug.kombination(T("Volle Last"), V=0.0, N=80.0)
    p.verbindung(T("Stützenkopf mit Strebe"), art="stahlknoten", stahlknoten={
        "stuetzenende": "endet", "anschluesse": [{"verbindung": ecke.kennung, "seite": "rechts"},
                                                 {"verbindung": zug.kennung, "seite": "links", "z": -40.0}]})

    einer = [{"verbindung": ecke.kennung, "seite": "rechts"}]
    p.verbindung(T("Zu dünne Stütze"), art="stahlknoten", stahlknoten={"anschluesse": einer}).kombination(
        T("Volle Last"), V=60.0, N=-1700.0, M=40.0)
    p.verbindung(T("Zwei am selben Ort"), art="stahlknoten", stahlknoten={
        "anschluesse": [*einer, {"verbindung": zug.kennung, "seite": "rechts", "z": 200.0}]}).kombination(
        T("Volle Last"), V=0.0, N=-100.0)
    p.verbindung(T("Noch ohne Verbindung"), art="stahlknoten", stahlknoten={
        "anschluesse": [*einer, {"seite": "links"}]}).kombination(T("Volle Last"), V=0.0, N=-100.0)


def _rohre(p: Projekt) -> None:
    """
    Ein Rundrohr mit langen Nähten: am Schlitz trägt es voll; mit kürzeren nicht mehr. Ein Rechteckrohr
    mit der kürzeren Seite am Blech. Eines unter Druck: auf 140 mm freiem Blech kann es knicken. Eines mit zu
    kurzen Nähten, das auch am Schlitz keinen Nachweis hat. Eines, das der Naht des Blechs zu nah kommt.
    """
    rund = p.verbindung(T("Rundrohr am Knotenblech"), art="rohranschluss", rohranschluss={
        "rohr": "ROR 114.3 x 5", "g": 90.0, "l_K": 360.0})
    rund.kombination(T("Volle Last"), V=0.0, N=300.0)
    rund.kombination(T("Bauzustand"), V=0.0, N=40.0)
    p.verbindung(T("Rundrohr mit kürzeren Nähten"), art="rohranschluss", rohranschluss={
        "rohr": "ROR 88.9 x 5", "l_S": 100.0}).kombination(T("Volle Last"), V=0.0, N=200.0)
    p.verbindung(T("Flaches Rohr am Knotenblech"), art="rohranschluss", rohranschluss={
        "rohr": "RRW 120 x 80 x 5", "seite": "kurz", "alpha": 60.0, "e_N": 20.0}).kombination(
        T("Volle Last"), V=0.0, N=220.0)
    p.verbindung(T("Rohr unter Druck"), art="rohranschluss", rohranschluss={
        "alpha": 90.0, "g": 140.0, "l_K": 240.0}).kombination(T("Mit Wind"), V=0.0, N=-150.0)
    p.verbindung(T("Zu kurze Nähte am Rohr"), art="rohranschluss", rohranschluss={"l_S": 80.0}).kombination(
        T("Volle Last"), V=0.0, N=300.0)
    p.verbindung(T("Rohr zu nah an der Naht"), art="rohranschluss", rohranschluss={"g": 50.0}).kombination(
        T("Volle Last"), V=0.0, N=80.0)


def _fuss_mit_streben(p: Projekt) -> None:
    """
    Ein Fuss unter zwei Streben, dazu eine Kombination von Hand. Zieht und drückt derselbe Wind, hebt er in
    der anderen Kombination ab. Ein gelenkiger Fuss, dem ein Moment bleibt. Einer mit einer anderen Stütze als
    der Knoten, einer, in dessen Platte das Blech der Strebe reicht, und einer, dessen Knoten nicht rechnet.
    """
    links = p.verbindung(T("Strebe links am Fuss"), art="knotenblech", tragend="HEB 200")
    rechts = p.verbindung(T("Strebe rechts am Fuss"), art="knotenblech", tragend="HEB 200")
    for name, l, r in ((T("Mit Wind"), 50.0, -30.0), (T("Wind hebt ab"), -20.0, 60.0)):
        links.kombination(name, V=0.0, N=l)
        rechts.kombination(name, V=0.0, N=r)
    knoten = p.verbindung(T("Zwei Streben über dem Fuss"), art="stahlknoten", tragend="HEB 200", stahlknoten={
        "anschluesse": [{"verbindung": links.kennung, "seite": "links"},
                        {"verbindung": rechts.kennung, "seite": "rechts"}]})
    knoten.kombination(T("Mit Wind"), V=0.0, N=-300.0)
    knoten.kombination(T("Wind hebt ab"), V=0.0, N=60.0)
    unter = {"knoten": knoten.kennung, "z": -200.0}
    p.verbindung(T("Fuss mit zwei Streben"), art="einspannung", einspannung={
        "schub": "knagge", "verankerung": "produkt", "N_A": 90.0, "groesse": "M24", "t": 35.0,
        "datenblatt": T("Ankerbolzen, Datenblatt des Herstellers"), "vom_knoten": unter}).kombination(
        T("Bauzustand"), N=-50.0, V=10.0, M=15.0)
    p.verbindung(T("Gelenkiger Fuss mit Streben"), art="stuetzenfuss", stuetzenfuss={"vom_knoten": unter})
    p.verbindung(T("Andere Stütze als am Knoten"), art="einspannung", einspannung={
        "stuetze": "HEB 220", "vom_knoten": unter})
    p.verbindung(T("Blech in der Fussplatte"), art="einspannung", einspannung={
        "vom_knoten": {**unter, "z": -120.0}})
    offen = p.verbindung(T("Knoten ohne Anschluss"), art="stahlknoten", tragend="HEB 200")
    offen.kombination(T("Mit Wind"), V=0.0, N=-300.0)
    p.verbindung(T("Fuss unter einem leeren Knoten"), art="einspannung", einspannung={
        "vom_knoten": {**unter, "knoten": offen.kennung}}).kombination(T("Mit Wind"), N=-300.0, V=10.0, M=10.0)


def _freie_knoten(p: Projekt) -> None:
    """
    Der Knoten, mit dem man anfängt: ein schräger Träger an seinem Blech, unter Druck offen, weil eine einzelne
    Reihe Schrauben kein Moment um sich trägt. Eine Fahne an einem Rechteckrohr und eine am Steg, mit Kräften
    in allen Richtungen und mit dem Gelenk an der Naht. Eine Lasche, längs aufgeschweisst, und ein Blech auf dem
    Flansch, mit acht Schrauben. Ein Blech, das gegen den Steg eines Trägers drückt. Eine Fahne, durch die
    die Kraft von Rand zu Rand geht, die Schrauben neben der Mitte.
    Ein rundum geschweisster Träger. Zwei Wege: offen. Einer, dem eine Fuge fehlt, und einer mit Schrauben zu
    nah am Rand.
    """
    def knoten(name: str, teile: List[Dict[str, Any]], fugen: List[Dict[str, Any]], last: Dict[str, Any],
               **mehr: Any) -> VerbindungEintrag:
        nummern = [{"kennung": f"T{i}", **x} for i, x in enumerate(teile, 1)]
        return p.verbindung(name, art="freierknoten", freierknoten={
            "teile": nummern, "fugen": fugen, "gehalten": {"teil": "T1"}, "last": last, **mehr})

    def stuetze(profil: str = "HEB 200", **mehr: Any) -> Dict[str, Any]:
        return {"name": T("Stütze"), "profil": profil, "l": 1000.0, "z": -500.0, "neigung": 90.0, **mehr}

    schraeg = p.verbindung(T("Schräger Träger an der Stütze"), art="freierknoten",
                           freierknoten=startknoten().als_dict())
    schraeg.kombination(T("Volle Last"), V=60.0, N=20.0)
    schraeg.kombination(T("Mit Wind"), V=40.0, N=-15.0)

    def fahne(**mehr: Any) -> Dict[str, Any]:
        return {"name": T("Fahne"), "art": "blech", "b": 200.0, "t": 10.0, "l": 120.0, "x": 100.0, **mehr}

    ende = {"teil": "T2", "ende": "ende"}
    am_rohr = knoten(T("Fahne am Rechteckrohr"), [stuetze("RRW 200 x 200 x 10"), fahne()], [{"teil": "T2", "an": "T1"}],
                     ende, kraefte=[{"kombination": T("Mit Wind"), **ende, "V_y": 1.0, "M_z": 0.1, "M_x": 0.1}])
    am_rohr.kombination(T("Volle Last"), V=15.0, N=8.0)
    am_rohr.kombination(T("Mit Wind"), V=10.0, N=-8.0)
    am_steg = knoten(T("Fahne am Steg"), [stuetze(), fahne(x=0.0, y=4.5, drehung=90.0, l=140.0)],
                     [{"teil": "T2", "an": "T1", "a": 4.0}], {**ende, "weg": 140.0})
    am_steg.kombination(T("Volle Last"), V=60.0)

    laschen = knoten(T("Lasche längs geschweisst"), [
        stuetze("IPE 400"), {"name": T("Knotenblech"), "art": "blech", "b": 250.0, "t": 12.0, "l": 250.0, "x": 200.0},
        {"name": T("Lasche"), "art": "blech", "b": 80.0, "t": 10.0, "l": 350.0, "x": 300.0, "y": 11.0}],
        [{"teil": "T2", "an": "T1"}, {"teil": "T3", "an": "T2", "a": 4.0, "oben": True, "unten": True}],
        {"teil": "T3", "ende": "ende"})
    laschen.kombination(T("Volle Last"), V=0.0, N=110.0)
    laschen.kombination(T("Mit Wind"), V=0.0, N=-25.0)

    am_flansch = knoten(T("Blech auf dem Flansch"), [
        stuetze(), {"name": T("Lasche"), "art": "blech", "b": 360.0, "t": 8.0, "l": 500.0, "x": 104.0, "z": 200.0,
                    "neigung": 90.0, "drehung": 0.0, "rolle": 90.0}],
        [{"art": "schrauben", "teil": "T2", "an": "T1", "x": 137.5, "groesse": "M12",
          "reihen": 4, "spalten": 2, "p_1": 75.0, "p_2": 100.0}],
        ende)
    am_flansch.kombination(T("Volle Last"), V=0.0, N=150.0)

    drueckt = knoten(T("Blech unter Druck auf dem Flansch"), [stuetze("IPE 400"), fahne(x=200.0)],
                     [{"teil": "T2", "an": "T1"}], ende)
    drueckt.kombination(T("Volle Last"), V=0.0, N=-150.0)

    rundum = knoten(T("Träger rundum geschweisst"), [stuetze(), {"name": T("Träger"), "profil": "IPE 240", "x": 100.0}],
                    [{"teil": "T2", "an": "T1"}], ende)
    rundum.kombination(T("Volle Last"), V=40.0, M=-10.0)

    auf = knoten(T("Fahne über dem Träger"), [
        {"name": T("Träger"), "profil": "HEA 200", "l": 600.0},
        {"name": T("Fahne"), "art": "blech", "b": 240.0, "t": 15.0, "l": 160.0, "x": 220.0, "z": 215.0},
        {"name": T("Pfosten"), "art": "blech", "b": 180.0, "t": 15.0, "l": 400.0, "x": 300.0, "y": 15.0, "z": 215.0,
         "neigung": 90.0}],
        [{"teil": "T2", "an": "T1", "anfang": False, "unten": True},
         {"art": "schrauben", "teil": "T3", "an": "T2", "x": 60.0, "neben": 15.0, "spalten": 2}],
        {"teil": "T3", "ende": "ende"})
    auf.kombination(T("Volle Last"), V=0.0, N=-20.0)
    auf.kombination(T("Mit Wind"), V=0.0, N=60.0)

    strebe = {"name": T("Strebe"), "art": "blech", "b": 80.0, "t": 10.0, "l": 300.0, "x": 160.0, "y": 11.0}
    blech = {"name": T("Knotenblech"), "art": "blech", "b": 250.0, "t": 12.0, "l": 250.0, "x": 100.0}
    geschraubt = {"art": "schrauben", "teil": "T3", "an": "T2", "x": 70.0}
    am_ende = {"teil": "T3", "ende": "ende"}
    doppelt = knoten(T("Strebe mit zwei Wegen"), [stuetze(), blech, strebe],
                     [{"teil": "T2", "an": "T1"}, geschraubt, {"teil": "T3", "an": "T2", "a": 4.0}], am_ende)
    doppelt.kombination(T("Volle Last"), V=0.0, N=60.0)
    knoten(T("Strebe ohne Fuge"), [stuetze(), blech, strebe], [{"teil": "T2", "an": "T1"}], am_ende).kombination(
        T("Volle Last"), V=0.0, N=60.0)
    knoten(T("Strebe zu nah am Rand"), [stuetze(), blech, strebe],
           [{"teil": "T2", "an": "T1"}, {**geschraubt, "x": 40.0}], am_ende).kombination(T("Volle Last"), V=0.0, N=60.0)
