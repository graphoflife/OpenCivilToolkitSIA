"""
opencivil/core/sprache/fr.py -- die Sätze auf Französisch.

VERANTWORTUNG:
Zu jeder deutschen Vorlage die übersetzte, mit denselben Platzhaltern
(:class:`opencivil.core.sprache.text.T`), und zu jedem Begriff des Lexikons
sein Wort (:mod:`opencivil.core.sprache.lexikon`). Was hier fehlt, kommt
deutsch an. Ein Wort ohne Quelle ist noch nicht nachgeschlagen.
"""

from __future__ import annotations

from typing import Dict, FrozenSet

from opencivil.core.sprache.formen import Wort

#: Einzahl auch bei 0 und 1.5 (:data:`opencivil.core.sprache.text.EINZAHL`).
EINZAHL = "unter_zwei"

#: Die Wörter aus einem Buchstaben: am Satzanfang gross, kein Formelzeichen
#: (:func:`opencivil.core.sprache.text.satzanfang`).
EINBUCHSTABIG: FrozenSet[str] = frozenset({"à", "a", "y"})

#: Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
WOERTER: Dict[str, Wort] = {
    "Beton": Wort("béton", "bétons", "m"),
    "Betonstahl": Wort("acier d’armature", "aciers d’armature", "m"),
    "Baustahl": Wort("acier de construction", "aciers de construction", "m"),
    "Spannstahl": Wort("acier de précontrainte", "aciers de précontrainte", "m"),
    "Holz": Wort("bois", "bois", "m"),
    "Profilblechstahl": Wort("acier pour tôles profilées", "aciers pour tôles profilées", "m"),
    "Flüssigkeit": Wort("liquide", "liquides", "m"),
    "Mauerwerk": Wort("maçonnerie", "maçonneries", "f"),
}

SAETZE: Dict[str, str] = {
    "und": "et",
    "oder": "ou",
    "{art:m=Neuer|f=Neue|n=Neues} {art}":
        "{art:m=Nouveau|m'=Nouvel|f=Nouvelle} {art}",
    "{art:m=Eigener|f=Eigene|n=Eigenes} {art}":
        "{art:Sg} {art:m=personnalisé|f=personnalisée}",
    "{art:einen}":
        "{art:un}",
    "{art:keinen}":
        "{art:aucun}",
    "{art:kein}":
        "{art:aucun}",
    "{arten:kein}":
        "{arten:aucun}",

    # Die Seite: die Einstellungen und die Fassung (web/js/einstellungen.js, fassung.js).
    "Einstellungen":
        "Paramètres",
    "Fassung":
        "Version",
    "Fassung {nummer}":
        "Version {nummer}",
    "Datenfassung {nummer}":
        "Version des données {nummer}",
    "alle Fassungen":
        "toutes les versions",
    (
        "Die Form, in der Projekte gespeichert werden. Eine Datei aus einer älteren Datenfassung "
        "geht auf; eine aus einer neueren braucht eine neuere Fassung des Werkzeugs."):
        (
            "La forme sous laquelle les projets sont enregistrés. Un fichier d’une version des "
            "données plus ancienne s’ouvre ; un fichier d’une version plus récente demande une "
            "version plus récente de l’outil."),
    "Neu in Fassung {nummer}":
        "Nouveau dans la version {nummer}",
    "Sprache":
        "Langue",
    "In dieser Sprache spricht die Seite, und in ihr schreibt sie die Berichte.":
        "La page parle cette langue et rédige ses rapports dans celle-ci.",
    "Auch Claude antwortet in ihr.":
        "Claude y répond aussi.",
    "Ein Wechsel lädt die Seite neu; dein Stand bleibt.":
        "Un changement recharge la page ; votre travail reste.",
    "Massgebend ist die deutsche Fassung; die anderen Sprachen sind Übersetzungen.":
        "La version allemande fait foi ; les autres langues sont des traductions.",
    "Die Sprache der Seite – ein Wechsel lädt sie neu":
        "La langue de la page – un changement la recharge",
    "Sprache wechseln":
        "Changer de langue",
    (
        "Der jetzige Stand lässt sich in diesem Browser nicht ablegen. Was nicht als Datei "
        "gespeichert ist, wäre nach dem Wechsel weg."):
        (
            "L’état actuel ne peut pas être conservé dans ce navigateur. Ce qui n’est pas "
            "enregistré dans un fichier serait perdu après le changement."),
    "Trotzdem wechseln":
        "Changer quand même",
    "Die Seite lädt neu, in der gewählten Sprache.":
        "La page se recharge dans la langue choisie.",
    "Dieser Browser kann sich keine Wahl merken – die Sprache bleibt.":
        "Ce navigateur ne peut retenir aucun choix – la langue reste.",
    "Darstellung":
        "Affichage",
    "Die Seite hell oder dunkel. Die Wahl bleibt in diesem Browser, bis du sie änderst.":
        (
            "La page claire ou sombre. Le choix reste dans ce navigateur jusqu’à ce que vous le "
            "changiez."),
    "hell":
        "clair",
    "dunkel":
        "sombre",
    "Die Seite hell oder dunkel – Klicken schaltet um":
        "La page claire ou sombre – un clic bascule",
    "Programm":
        "Programme",
    "Updates":
        "Mises à jour",
    "Alles zurücksetzen":
        "Tout réinitialiser",
    (
        "Was die Seite für den Betrieb ohne Netz geladen hat, bleibt. Wer etwas behalten will, "
        "speichert es vorher als Datei; «Öffnen» holt es zurück."):
        (
            "Ce que la page a chargé pour fonctionner hors ligne reste. Qui veut garder quelque "
            "chose l’enregistre d’abord dans un fichier ; « Ouvrir » le récupère."),
    "Alle Projekte speichern":
        "Enregistrer tous les projets",
    "Alles zurücksetzen …":
        "Tout réinitialiser …",
    "«{name}»":
        "« {name} »",
    "alle Projekte mit ihren Sandboxen":
        "tous les projets avec leurs sandboxes",
    "das Projekt {name} mit seinen Sandboxen":
        "le projet {name} avec ses sandboxes",
    "die {n} Projekte {namen} mit ihren Sandboxen":
        "les {n} projets {namen} avec leurs sandboxes",
    "einen aufbewahrten Stand":
        "un état conservé",
    "{n} aufbewahrte Stände":
        "{n} états conservés",
    (
        "die Einstellungen der Oberfläche, etwa die Darstellung, wo die Werkzeuge im "
        "Zeichenfenster stehen und welche Bereiche zugeklappt sind"):
        (
            "les réglages de l’interface, par exemple l’affichage, l’emplacement des outils dans "
            "la fenêtre de dessin et les sections repliées"),
    (
        "Löscht den Arbeitsstand in {datei}: {projekte}. Dazu alles, was diese Seite in deinem "
        "Browser abgelegt hat: {rest}."):
        (
            "Supprime l’état de travail dans {datei} : {projekte}. Ainsi que tout ce que cette "
            "page a conservé dans votre navigateur : {rest}."),
    "Löscht alles, was diese Seite in deinem Browser abgelegt hat: {alles}.":
        "Supprime tout ce que cette page a conservé dans votre navigateur : {alles}.",
    "Danach beginnt die Seite wie beim ersten Besuch, hell und mit dem Beispiel.":
        "Ensuite, la page recommence comme à la première visite, claire et avec l’exemple.",
    (
        "Der jetzige Stand ist noch nicht als Datei gespeichert. Zurücksetzen lässt sich nicht "
        "zurücknehmen."):
        (
            "L’état actuel n’est pas encore enregistré dans un fichier. La réinitialisation est "
            "irréversible."),
    "Zurücksetzen lässt sich nicht zurücknehmen.":
        "La réinitialisation est irréversible.",
    "Zurücksetzen":
        "Réinitialiser",
    "Der Arbeitsstand und alles im Browser gehen weg; die Seite beginnt neu, mit dem Beispiel.":
        (
            "L’état de travail et tout ce qui est dans le navigateur disparaissent ; la page "
            "recommence, avec l’exemple."),
    "Alles im Browser geht weg; die Seite beginnt neu, mit dem Beispiel.":
        "Tout ce qui est dans le navigateur disparaît ; la page recommence, avec l’exemple.",
}

#: Die deutschen Sätze, deren Übersetzung nochmals zu lesen ist: ihr deutscher
#: Satz hat sich geändert, und die Übersetzung zog mit
#: (``werkzeug/sprache_nachziehen.py``). Sie gilt weiter; fertig ist die
#: Sprache erst, wenn hier nichts mehr steht.
ZU_PRUEFEN: FrozenSet[str] = frozenset()
