"""
Die Zahlen des Bodens, die bis 2026-12-18 an Grundbruch, Setzungsschicht,
Pfahlschicht und Böschung standen -- in den Tests seither die eines eigenen
Bodens, mit den Vorgaben von damals und γ_g = γ bei Grundbruch und Pfahl, wie
der Übergang sie einer alten Datei gibt (opencivil/projekt/uebergang_boden.py).

So bleibt ein Test, wie er war: ``pfahlschicht(p, t, "Kies", d=20.0,
phi_k=34.0)`` statt ``t.schicht("Kies", d=20.0, phi_k=34.0)``.
"""

from opencivil.projekt.uebergang_boden import KENNWERTE, LOCKERGESTEIN, VORGABEN


def eigener_boden(p, liste, name="", **werte):
    """
    Ein eigener Boden im Projekt ``p`` mit diesen Zahlen; wo eine fehlt, die
    Vorgabe der App ``liste`` von damals, sonst die des Lockergesteins.
    """
    alle = {**LOCKERGESTEIN, **VORGABEN[liste], **werte}
    if liste in ("grundbrueche", "pfaehle") and "gamma_g" not in werte:
        alle["gamma_g"] = alle["gamma"]
    return p.eigener_boden(name=name, **alle) if name else p.eigener_boden(**alle)


def mit_boden(p, liste, felder):
    """
    ``felder`` ohne die Zahlen des Bodens, dafür mit ``boden``: einem eigenen
    mit diesen Zahlen -- ausser wer ``boden`` selbst nennt.
    """
    felder = dict(felder)
    werte = {k: felder.pop(k) for k in KENNWERTE if k in felder}
    if "boden" not in felder:
        felder["boden"] = eigener_boden(p, liste, **werte).kennung
    return felder


def grundbruch(p, name, **felder):
    """Ein Grundbruch «name», wie bis 2026-12-18 ``p.grundbruch(name, phi_k=…)``."""
    return p.grundbruch(name, **mit_boden(p, "grundbrueche", felder))


def pfahlschicht(p, t, name, **felder):
    """Eine Schicht des Pfahls ``t``, wie bis 2026-12-18 ``t.schicht(name, phi_k=…)``."""
    return t.schicht(name, **mit_boden(p, "pfaehle", felder))


def boeschungsschicht(p, b, punkte, **felder):
    """Eine Schicht der Böschung ``b``, wie bis 2026-12-18 ``b.schicht(punkte, phi_k=…)``."""
    return b.schicht(punkte, **mit_boden(p, "boeschungen", felder))


def unendlich_lang(p, b, **felder):
    """
    Die Böschung ``b`` als unendlich langer Hang, wie bis 2026-12-18
    ``b.unendlich_lang(alpha=…, phi_k=…)`` -- ein neuer Boden nur, wo Zahlen
    des Bodens dastehen oder der Hang noch keinen hat.
    """
    if any(k in felder for k in KENNWERTE) or not b.hang.boden:
        felder = mit_boden(p, "boeschungen", felder)
    return b.unendlich_lang(**felder)
