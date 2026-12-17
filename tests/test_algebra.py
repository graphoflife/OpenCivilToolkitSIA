"""
Die exakte Algebra (:mod:`opencivil.algebra`), gebaut fuer das Balkensystem
analytisch (Plan vom 2026-12-17): Zahlen mit Wurzeln, Polynome in mehreren
Veraenderlichen, Brueche davon, Nullstellen und lineare Gleichungen -- alles
ohne Rundung. Zufaellige Faelle mit festem Startwert: dieselben bei jedem Lauf.
"""

import math
import random
import unittest
from fractions import Fraction as F

from opencivil.algebra import (
    EINS, NULL, NichtTeilbar, Polynom, Quotient, Singulaer, Unendlich, Zahl, ZuGross,
    geteilt, ggt, grenzwert, inhalt, koeffizient, loese, nullstellen, teilen, vorzeichen,
    wurzel,
)
from opencivil.algebra.zahl import KURZ, SUCHE, ZuFein, wurzel_kurz

X, Y, Z = (Polynom.variable(n) for n in ("x", "y", "z"))
ALPHA, OMEGA = Polynom.variable("alpha"), Polynom.variable("Omega")
XI = Polynom.variable("xi")
W2, W3, W5 = wurzel(2), wurzel(3), wurzel(5)


def _zufallspolynom(rng: random.Random, namen, grad: int) -> Polynom:
    p = NULL
    for _ in range(rng.randint(2, 5)):
        m = EINS
        for v in namen:
            m = m * v ** rng.randint(0, grad)
        p = p + rng.randint(-9, 9) * m
    return p


class TestZahl(unittest.TestCase):

    def test_wurzeln_vereinfacht(self):
        self.assertEqual(W2 * W2, 2)
        self.assertIs(type(W2 * W2), int)
        self.assertEqual(wurzel(12), 2 * W3)
        self.assertEqual(wurzel(F(1, 2)), W2 / 2)
        self.assertEqual(wurzel(F(9, 4)), F(3, 2))
        self.assertEqual(wurzel(0), 0)
        with self.assertRaises(ValueError):
            wurzel(-1)

    def test_kurze_wurzel(self):
        """
        Nur bis zum Radikanden KURZ gesucht: 10007 ist prim und groesser,
        als Quadrat aber kein Radikand. Ein Produkt grosser Primzahlen voll zu
        zerlegen dauerte Minuten -- kurz ist es nicht, und es kommt sofort None.
        """
        self.assertEqual(wurzel_kurz(12), 2 * W3)
        self.assertEqual(wurzel_kurz(F(1, 2)), W2 / 2)
        self.assertEqual(wurzel_kurz(3 * 10007 ** 2), 10007 * W3)
        self.assertEqual(wurzel_kurz(F(9973, 4)), wurzel(9973) / 2)
        self.assertGreater(10007, KURZ)
        self.assertIsNone(wurzel_kurz(10007))
        self.assertIsNone(wurzel_kurz(1_000_000_007 * 998_244_353 * 1_000_000_009))
        # Ein Quadrat grosser Teiler, darunter kleine Primzahlen, zusammen ueber KURZ.
        self.assertIsNone(wurzel_kurz(30030 * (10007 * 10009) ** 2))
        self.assertEqual(wurzel(30030 * (10007 * 10009) ** 2), 10007 * 10009 * wurzel(30030))
        self.assertEqual(wurzel_kurz(0), 0)
        with self.assertRaises(ValueError):
            wurzel_kurz(-1)

    def test_wurzel_zu_fein(self):
        """
        Teiler ueber SUCHE, deren Produkt kein Quadrat ist: ob noch ein Quadrat
        darin steckt, sagte erst eine Suche von Stunden -- ZuFein. Ein Quadrat
        dagegen geht sofort, wie gross es auch ist: die Laenge eines
        senkrechten Stabs, dessen Knoten mit sechzehn Stellen getippt ist.
        """
        drei = 1_000_000_007 * 998_244_353 * 1_000_000_009
        self.assertGreater(drei, SUCHE ** 3)
        with self.assertRaises(ZuFein):
            wurzel(drei)
        with self.assertRaises(ZuFein):
            wurzel(F("0.7071067811865476") ** 2 + 1)
        lang = F("0.7071067811865476")
        self.assertEqual(wurzel(lang ** 2), lang)
        self.assertEqual(wurzel(2 * (10 ** 20 + 39) ** 2), (10 ** 20 + 39) * W2)
        # Unter SUCHE³ entscheidet die Suche immer: zwei Primzahlen knapp unter 10⁹.
        zwei = 999_999_937 * 999_999_929
        self.assertLess(zwei, SUCHE ** 3)
        self.assertEqual(wurzel(zwei) * wurzel(zwei), zwei)

    def test_ganze_bleiben_ganz(self):
        self.assertIs(type(koeffizient(F(4, 2))), int)
        self.assertIs(type(geteilt(6, 3)), int)
        self.assertEqual(geteilt(1, 3), F(1, 3))
        self.assertEqual(geteilt(W2, W2), 1)
        with self.assertRaises(ZeroDivisionError):
            geteilt(1, 0)
        with self.assertRaises(TypeError):
            koeffizient(0.5)

    def test_koerpergesetze(self):
        rng = random.Random(1)

        def zufall():
            return F(rng.randint(-5, 5), rng.randint(1, 4)) + rng.randint(-3, 3) * W2 \
                + rng.randint(-3, 3) * W3 + rng.randint(-2, 2) * W5

        for _ in range(60):
            a, b, c = zufall(), zufall(), zufall()
            self.assertEqual((a + b) * c, a * c + b * c)
            self.assertEqual(a - a, 0)
            if a:
                self.assertEqual(a * geteilt(1, a), 1)
                self.assertEqual(geteilt(b, a) * a, b)

    def test_kehrwert_ueber_mehrere_wurzeln(self):
        a = 1 + W2 + W3
        self.assertEqual(a * a.kehrwert(), 1)
        self.assertAlmostEqual(float(a.kehrwert()), 1 / (1 + 2 ** 0.5 + 3 ** 0.5))

    def test_vorzeichen_genau(self):
        self.assertEqual(vorzeichen(W2 - F(141421356, 10 ** 8)), 1)
        self.assertEqual(vorzeichen(W2 - F(141421357, 10 ** 8)), -1)
        # √2·10^20 = 141421356237309504880.1688…: zu eng fuer Kommazahlen.
        self.assertEqual(vorzeichen(W2 * 10 ** 20 - 141421356237309504880), 1)
        self.assertEqual(vorzeichen(W2 * 10 ** 20 - 141421356237309504881), -1)
        # Brueche bis auf 10^-21 und 10^-25 an √2 + √3, mit 80 Stellen nachgerechnet.
        self.assertEqual(vorzeichen(W2 + W3 - F(14929529458, 4745160515)), 1)
        self.assertEqual(vorzeichen(W2 + W3 - F(3051338950791, 969829166278)), -1)
        self.assertTrue(W2 < W3 and -W2 < 0 and abs(-W2) == W2)


class TestPolynom(unittest.TestCase):

    def test_rechnen(self):
        self.assertEqual((X + Y) ** 2, X ** 2 + 2 * X * Y + Y ** 2)
        self.assertEqual((X + 1) * (X - 1), X ** 2 - 1)
        self.assertEqual(Polynom({(("x", 2), ("y", 1)): 3, (): -1}), 3 * X ** 2 * Y - 1)
        self.assertEqual(Polynom.aus_koeffizient(2), 2)
        self.assertEqual(hash(Polynom.aus_koeffizient(2)), hash(2))
        self.assertEqual(Polynom(), 0)
        self.assertTrue(all(type(c) is int for c in ((3 * X + 1) * (X - 7)).terme.values()))

    def test_gestalt(self):
        p = X * Y ** 2 + Z
        self.assertEqual(p.variablen, {"x", "y", "z"})
        self.assertEqual((p.grad(), p.grad("y"), p.grad("w"), NULL.grad()), (3, 2, 0, -1))
        self.assertEqual(p.reihe("y"), [Z, NULL, X])
        self.assertEqual(Polynom.aus_reihe("y", p.reihe("y")), p)
        self.assertEqual(p.leitkoeffizient("y"), X)

    def test_einsetzen_und_ableiten(self):
        self.assertEqual((XI ** 3 - 2 * XI + 1).wert({"xi": F(1, 2)}), F(1, 8))
        self.assertEqual((X * Y + Y).einsetzen({"y": X + 1}), X ** 2 + 2 * X + 1)
        self.assertEqual((3 * X ** 2 * Y).ableitung("x"), 6 * X * Y)
        self.assertEqual((X * Y).stammfunktion("y"), X * Y ** 2 / 2)
        self.assertEqual(X.ableitung("q"), NULL)
        self.assertAlmostEqual((X ** 2 + W2 * Y).zahlwert({"x": 0.5, "y": 2.0}), 0.25 + 2 * 2 ** 0.5)
        with self.assertRaises(TypeError):
            X.einsetzen({"x": 0.5})

    def test_ordnung_nach_dem_alphabet(self):
        """Die Ordnung haengt nicht davon ab, welcher Name zuerst ein Feld bekam."""
        spaet, frueh = Polynom.variable("zz_zuerst"), Polynom.variable("aa_danach")
        p = spaet ** 3 + frueh
        self.assertEqual(p.leitglied()[1], 1)
        self.assertEqual(str(p), "aa_danach + zz_zuerst^3")
        self.assertEqual((-2 * frueh + 4 * spaet ** 5).normiert(), frueh - 2 * spaet ** 5)

    def test_normiert(self):
        self.assertEqual((-2 * X + 4).normiert(), X - 2)
        self.assertEqual((X / 2 + F(1, 3)).normiert(), 3 * X + 2)
        self.assertEqual((W2 * X + 2).normiert(), X + W2)

    def test_exponenten_begrenzt(self):
        with self.assertRaises(ValueError):
            X ** 40000
        with self.assertRaises(ValueError):
            Polynom.variable("x", 1 << 16)

    def test_genau_teilen(self):
        rng = random.Random(2)
        for _ in range(80):
            namen = rng.sample([X, Y, Z], rng.randint(1, 3))
            a, b = _zufallspolynom(rng, namen, 3), _zufallspolynom(rng, namen, 2)
            if a and b:
                self.assertEqual(teilen(a * b, b), a)
        with self.assertRaises(NichtTeilbar):
            teilen(X * Y + 1, X + 1)
        with self.assertRaises(NichtTeilbar):
            teilen(X ** 2 + 1, X + 1)
        with self.assertRaises(ZeroDivisionError):
            teilen(X, NULL)

    def test_ggt_an_zufaelligen_polynomen(self):
        """Der ggT enthaelt den gemeinsamen Faktor, und was nach ihm bleibt, ist teilerfremd."""
        rng = random.Random(7)
        geprueft = 0
        for _ in range(200):
            namen = rng.sample([X, Y, Z], rng.randint(1, 3))
            g, u, v = (_zufallspolynom(rng, namen, 2) for _ in range(3))
            if not (g and u and v):
                continue
            a, b = g * u, g * v
            h = ggt(a, b)
            if not g.ist_konstant:
                teilen(h, g.normiert())
            self.assertTrue(ggt(teilen(a, h), teilen(b, h)).ist_konstant)
            geprueft += 1
        self.assertGreater(geprueft, 150)

    def test_ggt_verschiedener_veraenderlicher(self):
        """Hat eines Veraenderliche, die dem anderen fehlen, teilt der ggT jeden Koeffizienten nach ihnen."""
        self.assertEqual(ggt((X + 1) * (Y + 2), (X + 1) * Z), X + 1)
        self.assertEqual(ggt((X + W2) * (Y * Z + 1), (X + W2) * (X - Y)), X + W2)
        self.assertEqual(ggt(ALPHA * X + ALPHA, ALPHA * Z), ALPHA)
        self.assertTrue(ggt(X * Y + 1, Z + 3).ist_konstant)

    def test_probe_auf_teilerfremd(self):
        """
        Die schnelle Probe (ERST DIE PROBE in polynom.py) sagt «teilerfremd»
        nie, wo es einen gemeinsamen Teiler gibt -- auch mit Wurzeln --, und
        der ggT ist mit ihr derselbe wie ohne sie.
        """
        from unittest import mock
        from opencivil.algebra import polynom
        rng = random.Random(11)
        erkannt = teilerfremd = 0
        for _ in range(300):
            namen = rng.sample([X, Y, Z, ALPHA], rng.randint(2, 4))
            g, u, v = (_zufallspolynom(rng, namen, 2) for _ in range(3))
            if rng.random() < 0.3:
                u = u + W3 * _zufallspolynom(rng, namen, 1)
            if not (g and u and v):
                continue
            if not g.ist_konstant:
                self.assertFalse(polynom._teilerfremd(g * u, g * v), (g, u, v))
            schnell = ggt(u, v)
            with mock.patch.object(polynom, "_teilerfremd", return_value=False):
                langsam = ggt(u, v)
            self.assertEqual(schnell, langsam)
            if langsam.ist_konstant:
                teilerfremd += 1
                erkannt += polynom._teilerfremd(u, v)
        # Die Probe lohnt sich: die meisten teilerfremden Paare erkennt sie.
        self.assertGreater(erkannt, 0.8 * teilerfremd)

    def test_ggt_mit_wurzeln_und_inhalt(self):
        self.assertEqual(ggt((X - W2) * (X + 1), (X - W2) * (X - 3)), X - W2)
        self.assertEqual(ggt((X - 1) * (X + 2) * (ALPHA + 3), (X - 1) * (ALPHA + 3) ** 2 * (X * ALPHA + 1)),
                         ((X - 1) * (ALPHA + 3)).normiert())
        self.assertEqual(inhalt((ALPHA + 1) * X ** 2 + (ALPHA + 1) * (ALPHA - 2), "x"), ALPHA + 1)
        self.assertEqual(ggt(NULL, -2 * X), X)


class TestQuotient(unittest.TestCase):

    def test_gekuerzt_in_fester_form(self):
        q = Quotient((ALPHA + 12) * (ALPHA + 1), (ALPHA + 3) * (ALPHA + 1))
        self.assertEqual((q.zaehler, q.nenner), (ALPHA + 12, ALPHA + 3))
        r = Quotient(ALPHA / 2 + F(1, 3), -(ALPHA / 4 + 1))
        self.assertEqual((r.zaehler, r.nenner), (-6 * ALPHA - 4, 3 * ALPHA + 12))
        s = Quotient(ALPHA, 2)
        self.assertEqual((s.zaehler, s.nenner), (ALPHA / 2, EINS))
        self.assertEqual(Quotient(0, ALPHA), 0)

    def test_rechnen(self):
        q, r = Quotient(ALPHA + 12, ALPHA + 3), Quotient(1, ALPHA - 1)
        self.assertEqual(q + r - r, q)
        self.assertEqual(q * q.kehrwert(), 1)
        self.assertEqual(Quotient(1, ALPHA + 1) + Quotient(1, ALPHA - 1), Quotient(2 * ALPHA, ALPHA ** 2 - 1))
        self.assertEqual(Quotient(ALPHA, ALPHA + 1) ** -2, Quotient((ALPHA + 1) ** 2, ALPHA ** 2))
        self.assertEqual(1 / Quotient(ALPHA), Quotient(1, ALPHA))
        self.assertEqual(Quotient(ALPHA ** 2, ALPHA + 1).ableitung("alpha"),
                         Quotient(ALPHA ** 2 + 2 * ALPHA, (ALPHA + 1) ** 2))

    def test_grenzwert(self):
        self.assertEqual(Quotient(2 * OMEGA + 1, OMEGA + 3).grenzwert("Omega"), 2)
        self.assertEqual(Quotient(OMEGA, OMEGA ** 2 + 1).grenzwert("Omega"), 0)
        with self.assertRaises(Unendlich):
            Quotient(OMEGA ** 2, OMEGA + 1).grenzwert("Omega")
        # Ungekuerzt: der gemeinsame Faktor hebt sich in den Leitkoeffizienten auf.
        self.assertEqual(grenzwert((OMEGA + 1) * (ALPHA * OMEGA + 1), (OMEGA + 1) * (OMEGA + 2), "Omega"), ALPHA)

    def test_sicheres_vorzeichen(self):
        self.assertEqual(Quotient(ALPHA + 12, ALPHA + 3).sicheres_vorzeichen(), 1)
        self.assertEqual(Quotient(-1, ALPHA + 1).sicheres_vorzeichen(), -1)
        self.assertIsNone(Quotient(ALPHA - 1, ALPHA + 1).sicheres_vorzeichen())
        self.assertEqual(Quotient(0).sicheres_vorzeichen(), 0)

    def test_was_nicht_geht(self):
        with self.assertRaises(ZeroDivisionError):
            Quotient(1, ALPHA - 2).einsetzen({"alpha": 2})
        with self.assertRaises(ValueError):
            Quotient(XI, XI + 1).stammfunktion("xi")
        with self.assertRaises(ValueError):
            Quotient(1, ALPHA).konstante()
        self.assertEqual(Quotient(XI, ALPHA).stammfunktion("xi"), Quotient(XI ** 2, 2 * ALPHA))


class TestNullstellen(unittest.TestCase):

    def _genau(self, p, von, bis):
        stellen = nullstellen(p, "xi", von, bis)
        self.assertTrue(all(n.ist_genau for n in stellen), stellen)
        return [n.genau for n in stellen]

    def test_lehrbuchfaelle(self):
        # Einfacher Balken: V = 1/2 − ξ, null in der Mitte.
        self.assertEqual(self._genau(F(1, 2) - XI, 0, 1), [F(1, 2)])
        # Dreieckslast: M = (ξ − ξ³)/6 hat ihr Groesstes bei ξ = 1/√3, dort √3/27.
        M = (XI - XI ** 3) / 6
        (stelle,) = self._genau(M.ableitung("xi"), 0, 1)
        self.assertEqual(stelle, W3 / 3)
        self.assertEqual(M.wert({"xi": stelle}), W3 / 27)
        # Einseitig eingespannt: 8ξ³ − 9ξ² + 1 = (ξ − 1)(8ξ² − ξ − 1), ξ = 1 liegt am Rand.
        self.assertEqual(self._genau(8 * XI ** 3 - 9 * XI ** 2 + 1, 0, 1), [(1 + wurzel(33)) / 16])

    def test_mehrfach_und_rational(self):
        p = (XI - F(1, 3)) ** 2 * (XI - F(1, 2))
        self.assertEqual(self._genau(p, 0, 1), [F(1, 3), F(1, 2)])

    def test_mit_wurzeln(self):
        self.assertEqual(self._genau(W2 * XI - 1, 0, 1), [W2 / 2])
        self.assertEqual(self._genau(XI ** 2 - W2 * XI + F(1, 4), 0, 2), [(W2 - 1) / 2, (W2 + 1) / 2])
        self.assertEqual(self._genau(XI ** 2 - 2 * W2 * XI - 1, -5, 5), [W2 - W3, W2 + W3])

    def test_genaehert(self):
        (n,) = nullstellen(XI ** 3 - 2, "xi", 0, 2)
        self.assertFalse(n.ist_genau)
        self.assertAlmostEqual(n.naeherung, 2 ** (1 / 3), places=12)
        self.assertTrue(n.unten ** 3 < 2 < n.oben ** 3)
        (m,) = nullstellen(XI ** 5 - XI - 1, "xi", 0, 2)
        self.assertAlmostEqual(m.naeherung, 1.1673039782614187, places=12)

    def test_lange_wurzel_genaehert(self):
        """
        Die Diskriminante ist ein Produkt grosser Primzahlen: ihre Wurzel
        liest niemand, die Stelle steht genaehert da -- und sofort, statt dass
        die Zerlegung minutenlang laeuft (Rahmen in EI und q, 2026-12-17).
        """
        q = 1_000_000_007 * 998_244_353 * 1_000_000_009
        (n,) = nullstellen(XI ** 2 - q, "xi", 0, 10 ** 14)
        self.assertFalse(n.ist_genau)
        self.assertAlmostEqual(n.naeherung / math.sqrt(q), 1, places=12)
        self.assertTrue(n.unten ** 2 < q < n.oben ** 2)

    def test_was_nicht_geht(self):
        self.assertEqual(nullstellen(Polynom.aus_koeffizient(3), "xi", 0, 1), [])
        self.assertEqual(nullstellen(XI - 2, "xi", 0, 1), [])
        with self.assertRaises(ValueError):
            nullstellen(XI + ALPHA, "xi", 0, 1)


class TestLoese(unittest.TestCase):

    def test_zahlen(self):
        self.assertEqual(loese([[2, 1], [1, 3]], [[1, 2]]).quotienten(), [[F(1, 5), F(3, 5)]])
        self.assertEqual(loese([[0, 1], [1, 0]], [[5, 7]]).quotienten(), [[7, 5]])
        self.assertEqual(loese([[F(1, 2), F(1, 3)], [F(1, 4), 1]], [[1, 1]]).quotienten(), [[F(8, 5), F(3, 5)]])
        self.assertEqual(loese([[W2, 1], [1, W2]], [[1, 0]]).quotienten(), [[W2, -1]])

    def test_duenn_und_mehrere_rechte_seiten(self):
        l = loese([{0: 4, 1: -2}, {0: -2, 1: 4, 2: -2}, {1: -2, 2: 4}], [{0: 1}, {2: 2}])
        self.assertEqual(l.quotienten(), [[F(3, 8), F(1, 4), F(1, 8)], [F(1, 4), F(1, 2), F(3, 4)]])
        self.assertEqual(l.quotient(1, 2), F(3, 4))

    def test_allgemein(self):
        l = loese([[ALPHA + 1, -1], [-1, 1]], [[0, 1]])
        self.assertEqual(l.quotienten(), [[Quotient(1, ALPHA), Quotient(ALPHA + 1, ALPHA)]])

    def test_zufaellig_allgemein_exakt_geprueft(self):
        """K·x − f ist genau null -- und mit α eingesetzt gibt es, was die Zahlen direkt geben."""
        rng = random.Random(3)
        for _ in range(6):
            n = 6
            K = [{} for _ in range(n)]
            for i in range(n):
                for j in range(i, n):
                    if i == j or rng.random() < 0.4:
                        w = rng.randint(-3, 3) + rng.randint(-2, 2) * ALPHA
                        if i == j:
                            w = w + 10 + 3 * ALPHA
                        K[i][j] = K[j][i] = w
            f = [{i: rng.randint(-5, 5) for i in range(n)}]
            x = loese(K, f).quotienten()[0]
            for i in range(n):
                rest = sum((Quotient(w) * x[j] for j, w in K[i].items()), Quotient(0)) - f[0][i]
                self.assertEqual(rest, 0)
            zahlen = [{j: w.wert({"alpha": 3}) for j, w in zeile.items()} for zeile in K]
            self.assertEqual([q.wert({"alpha": 3}) for q in x], loese(zahlen, f).quotienten()[0])

    def test_starrer_stab_als_grenzwert(self):
        """Zwei Federn hintereinander, die zweite Ω: am Ende verschiebt sich alles um 1."""
        l = loese([[OMEGA + 1, -OMEGA], [-OMEGA, OMEGA]], [[0, 1]])
        self.assertEqual([grenzwert(z, l.nenner, "Omega") for z in l.zaehler[0]], [1, 1])
        self.assertEqual(l.quotient(0, 1), Quotient(OMEGA + 1, OMEGA))

    def test_singulaer(self):
        with self.assertRaises(Singulaer) as fall:
            loese([[1, 1, 0], [1, 1, 0], [0, 0, 1]], [[1, 1, 1]])
        self.assertEqual(fall.exception.unbekannte, 1)
        with self.assertRaises(Singulaer):
            loese([[ALPHA, ALPHA], [1, 1]], [[1, 1]])

    def test_zu_gross(self):
        K = [[ALPHA + i + j + (5 if i == j else 0) for j in range(4)] for i in range(4)]
        with self.assertRaises(ZuGross) as fall:
            loese(K, [[1, 0, 0, 0]], grenze=1)
        self.assertEqual(fall.exception.grenze, 1)
        self.assertGreater(fall.exception.glieder, 1)
        loese(K, [[1, 0, 0, 0]], grenze=100)


if __name__ == "__main__":
    unittest.main()
