"""
Die Lasten eines Balkensystems und einer Decke aus der App «Schnee und Wind»:
dieselben Ergebnisse wie von Hand, mit dem Gebäude ändern sie sich mit, und
was fehlt, steht an der Last. Die Schneelast selbst prüft tests/test_schnee.py,
die Windlast tests/test_wind.py.
"""

import unittest

from opencivil.einwirkungen.lastwahl import Windflaeche, gegen_die_flaeche
from opencivil.projekt import Projekt
from opencivil.projekt.meldung import ProjektFehler
from opencivil.web import dienst


def halle(p, **felder):
    return p.lastgebaeude("Halle", **{"H_M": 600.0, "b": 30.0, "d": 15.0, "h": 10.0,
                                      "alpha_1": 20.0, "alpha_2": 45.0, "wind": "mit", **felder})


def rahmen(p, lasten, umgekehrt=False):
    """Zwei Stützen und zwei Dachhälften, eingespannt; ``lasten(s, l)`` legt die Lasten auf ihre Stäbe."""
    s = p.balkensystem("Rahmen")
    s.lastfall("Last")
    q = s.querschnitt("B1", b=200.0, h=600.0)
    m = s.eigenes_material("Leimholz", E=11000.0)
    ecken = [(0.0, 0.0), (0.0, 5.0), (7.5, 7.5), (15.0, 5.0), (15.0, 0.0)]
    staebe = [s.linie(*((b, a) if umgekehrt else (a, b)), querschnitt=q, material=m)
              for a, b in zip(ecken, ecken[1:])]
    s.lager_an((0, 0), "eingespannt")
    s.lager_an((15, 0), "eingespannt")
    lasten(s, dict(zip(("wand_l", "dach_l", "dach_r", "wand_r"), staebe)))
    return s


def aus(v, quelle="schnee", **felder):
    return {"quelle": quelle, "gebaeude": v.kennung, "breite": 5.0, **felder}


def befund(p, s):
    a = p.aufbauen()
    r = a.bauteil(s.kennung).objekt.rechnung
    return a.werk.loese(*a.materialziele(), r.id).befunde[r.id]


def lagerkraefte(p, s):
    """Je Lager seine Kräfte im ersten Lastfall, in kN und kNm."""
    return {k: [w / 1e3 for w in werte]
            for k, werte in befund(p, s).ergebnis.faelle[0].lagerkraefte.items()}


def meldungen(p, s):
    return [(m.text, m.elemente, m.fehler, m.unfertig) for m in befund(p, s).ergebnis.meldungen]


def zeichnung(p, s):
    return dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(), "kennung": s.kennung})["zeichnung"]


class MitVergleich(unittest.TestCase):
    def gleich(self, eins, zwei, places=9):
        self.assertEqual(list(eins), list(zwei))
        for k in eins:
            for a, b in zip(eins[k], zwei[k], strict=True):
                self.assertAlmostEqual(a, b, places)


class TestSchneeAmStab(MitVergleich):
    #: Auf 600 m: s_k = 0.4·(1 + (600/350)²); links ist μ = 0.8, rechts bei 45° 0.4.
    S_K = 0.4 * (1.0 + (600.0 / 350.0) ** 2)

    def von_hand(self, links, rechts):
        p = Projekt(name="Hand")
        return lagerkraefte(p, rahmen(p, lambda s, l: [
            s.stablast(s.lastfaelle[0], l["dach_l"], wert=links, projiziert=True),
            s.stablast(s.lastfaelle[0], l["dach_r"], wert=rechts, projiziert=True)]))

    def aus_der_app(self, bild, **felder):
        p = Projekt(name="App")
        v = halle(p, **felder)
        return lagerkraefte(p, rahmen(p, lambda s, l: [
            s.stablast(s.lastfaelle[0], l["dach_l"], aus=aus(v, lastbild=bild, seite="links")),
            s.stablast(s.lastfaelle[0], l["dach_r"], aus=aus(v, lastbild=bild, seite="rechts"))]))

    def test_wie_von_hand(self):
        links, rechts = (5.0 * mu * self.S_K for mu in (0.8, 0.4))
        self.gleich(self.aus_der_app("gleich"), self.von_hand(links, rechts))
        self.gleich(self.aus_der_app("links"), self.von_hand(links / 2, rechts))
        self.gleich(self.aus_der_app("rechts"), self.von_hand(links, rechts / 2))

    def test_die_summe_ist_flaechenlast_mal_grundriss(self):
        R = self.aus_der_app("gleich")
        self.assertAlmostEqual(sum(r[1] for r in R.values()), 5.0 * 7.5 * 1.2 * self.S_K, 6)

    def test_mit_der_meereshoehe_aendert_sich_das_moment(self):
        tief, hoch = self.aus_der_app("gleich"), self.aus_der_app("gleich", H_M=1000.0)
        faktor = (1.0 + (1000.0 / 350.0) ** 2) / (1.0 + (600.0 / 350.0) ** 2)
        for k in tief:
            self.assertAlmostEqual(hoch[k][2], faktor * tief[k][2], 6)

    def test_ein_flachdach_hat_nur_ein_lastbild(self):
        p = Projekt(name="Flach")
        v = halle(p, dachform="flach")
        s = rahmen(p, lambda s, l: s.stablast(s.lastfaelle[0], l["dach_l"], aus=aus(v, lastbild="links")))
        self.assertIn("nur gleichmässig", meldungen(p, s)[0][0])

    def test_nur_eine_linienlast_kommt_aus_der_app(self):
        """Eine Einzellast behält ihre Zahl, auch wenn sie vorher aus der App kam."""
        p = Projekt(name="Einzel")
        v = halle(p)
        s = rahmen(p, lambda s, l: s.stablast(s.lastfaelle[0], l["dach_l"], "einzellast", 10.0,
                                              stelle=50.0, aus=aus(v)))
        self.assertEqual(s.bezuege(), [])
        self.assertAlmostEqual(sum(r[1] for r in lagerkraefte(p, s).values()), 10.0, 9)


class TestWindAmStab(MitVergleich):
    FLAECHEN = {"wand_l": "A", "dach_l": "E", "dach_r": "G", "wand_r": "B"}

    def system(self, umgekehrt=False, **felder):
        p = Projekt(name="App")
        v = halle(p)
        return p, rahmen(p, lambda s, l: [
            s.stablast(s.lastfaelle[0], l[wo], aus=aus(v, "wind", flaeche=f, **felder))
            for wo, f in self.FLAECHEN.items()], umgekehrt)

    def test_druck_zeigt_ins_gebaeude(self):
        """Links drückt der Wind nach rechts, rechts nach links, auf das Dach nach unten."""
        p, s = self.system()
        lasten = {g["kennung"]: g for g in zeichnung(p, s)["aus_schnee_wind"]}
        self.assertEqual({g["richtung"] for g in lasten.values()}, {"quer"})
        achsen = zeichnung(p, s)["achsen"]
        for l, hinein in zip(s.linien, ((1, 0), (0, -1), (0, -1), (-1, 0))):
            g, z = lasten[l.lasten[0].kennung], achsen[l.kennung]["z"]
            zeigt = g["wert"] * (z[0] * hinein[0] + z[1] * hinein[1])
            self.assertGreater(zeigt * g["q"], 0.0, l.kennung)
            self.assertAlmostEqual(abs(g["wert"]), 5.0 * abs(g["q"]), 9)

    def test_nichts_haengt_daran_wie_herum_der_stab_laeuft(self):
        eins, zwei = (dict(enumerate(lagerkraefte(*self.system(umgekehrt=u)).values()))
                      for u in (False, True))
        self.gleich(eins, zwei, 6)

    def test_umkehren_und_teilen_aendern_nichts(self):
        p, s = self.system()
        vorher = lagerkraefte(p, s)
        for l in list(s.linien):
            s.umkehren(l.kennung)
        s.teilen(s.linien[1].kennung, 2.0)
        self.assertIsNot(s.linien[1].lasten[0].aus, s.linien[2].lasten[0].aus)
        self.gleich(vorher, lagerkraefte(p, s), 6)

    def test_von_der_anderen_seite(self):
        """Umgekehrt trifft derselbe Druck von der anderen Seite auf den Stab."""
        p, s = self.system()
        eins = lagerkraefte(p, s)
        for l in s.linien:
            l.lasten[0].aus.umgekehrt = True
        self.gleich({k: [-w for w in werte] for k, werte in eins.items()}, lagerkraefte(p, s), 6)

    def test_wie_von_hand(self):
        p, s = self.system(druck="kleinst")
        werte = {g["kennung"]: g["wert"] for g in zeichnung(p, s)["aus_schnee_wind"]}
        ist = lagerkraefte(p, s)
        for l in s.linien:
            last = l.lasten[0]
            last.aus.quelle, last.wert_a, last.richtung = type(last.aus.quelle).HAND, werte[last.kennung], "quer"
        self.gleich(ist, lagerkraefte(Projekt.aus_dict(p.als_dict()), s), 9)

    def test_ein_stab_quer_zur_wand(self):
        """Zeigt keine Achse ins Gebäude, wirkt der Druck nach unten -- wie herum der Stab auch läuft."""
        for z in ((0.0, 0.0, 1.0), (0.0, 0.0, -1.0)):
            achse, vorzeichen = gegen_die_flaeche(Windflaeche.A, {"z": z}, False)
            self.assertEqual((achse, vorzeichen * z[2]), ("z", -1.0))

    def test_im_raum_die_achse_die_ins_gebaeude_zeigt(self):
        quer = {"y": (0.0, 1.0, 0.0), "z": (-1.0, 0.0, 0.0)}
        self.assertEqual(gegen_die_flaeche(Windflaeche.A, quer, True), ("z", -1.0))
        self.assertEqual(gegen_die_flaeche(Windflaeche.C, quer, True), ("y", -1.0))
        self.assertEqual(gegen_die_flaeche(Windflaeche.D, quer, True), ("y", 1.0))


class TestImRaum(unittest.TestCase):
    def kragstuetze(self, **felder):
        p = Projekt(name="Raum")
        v = halle(p)
        s = p.balkensystem3d("Stütze")
        s.lastfall("Last")
        l = s.linie((0, 0, 0), (0, 0, 4), querschnitt=s.querschnitt("Q", b=200.0, h=200.0),
                    material=s.eigenes_material("M", E=11000.0, G=690.0))
        s.lager_an((0, 0, 0), "eingespannt")
        s.stablast(s.lastfaelle[0], l, aus=aus(v, "wind", **felder))
        q = zeichnung(p, s)["aus_schnee_wind"][0]["q"]
        return [w / q / 5.0 / 4.0 for w in next(iter(lagerkraefte(p, s).values()))[:3]]

    def fast(self, ist, soll):
        for a, b in zip(ist, soll, strict=True):
            self.assertAlmostEqual(a, b, 9)

    def test_je_flaeche_ihre_richtung(self):
        """Das Lager hält dagegen: A drückt nach +x, B nach −x, C (hinten) nach −y, D nach +y."""
        for flaeche, soll in (("A", (-1, 0, 0)), ("B", (1, 0, 0)), ("C", (0, 1, 0)), ("D", (0, -1, 0))):
            self.fast(self.kragstuetze(flaeche=flaeche), soll)

    def test_die_achse_gewaehlt(self):
        """Eine der beiden Achsen zeigt in x, die andere in y."""
        self.assertEqual({tuple(round(abs(w), 9) for w in self.kragstuetze(flaeche="A", quer=q))
                          for q in ("y", "z")}, {(1, 0, 0), (0, 1, 0)})


class TestDecke(unittest.TestCase):
    def decke(self, **last):
        p = Projekt(name="Dach")
        v = halle(p, dachform="flach")
        d = p.decke("Dach")
        platte = d.platte([(0, 0), (6, 0), (6, 5), (0, 5)], beton=p.beton("C30/37"))
        for a, b in (((0, 0), (6, 0)), ((6, 0), (6, 5)), ((6, 5), (0, 5)), ((0, 5), (0, 0))):
            d.lager(a, b)
        lf = d.lastfall("Schnee")
        if "wert" not in last:
            last = {"aus": {"gebaeude": v.kennung, "quelle": "schnee", **last}}
        d.plattenlast(lf, platte, **last)
        return p, d, lf

    def test_wie_von_hand(self):
        q = 0.8 * TestSchneeAmStab.S_K
        app, hand = zeichnung(*self.decke()[:2]), zeichnung(*self.decke(wert=q)[:2])
        fall = [next(f for f in z["faelle"] if f["name"] == "Schnee") for z in (app, hand)]
        self.assertAlmostEqual(fall[0]["summe"], 30.0 * q, 5)
        self.assertAlmostEqual(fall[0]["summe"], fall[1]["summe"], 9)

    def test_was_die_zeichnung_zeigt(self):
        p, d, lf = self.decke()
        g, = zeichnung(p, d)["aus_schnee_wind"]
        self.assertEqual((g["kennung"], g["lastfall"], g["name"]),
                         (d.platten[0].kennung, lf.kennung, "Halle – Schnee auf dem Dach"))
        self.assertAlmostEqual(g["wert"], 0.8 * TestSchneeAmStab.S_K, 9)

    def test_nur_das_dach(self):
        with self.assertRaises(ProjektFehler):
            self.decke(quelle="wind", flaeche="A")

    def test_eine_flaechenlast_auf_einem_teil(self):
        p, d, lf = self.decke(quelle="wind", flaeche="E", druck="kleinst")
        v = p.schnee_wind[0]
        f = d.flaechenlast(lf, [(0, 0), (3, 0), (3, 5), (0, 5)],
                           aus={"quelle": "schnee", "gebaeude": v.kennung})
        lasten = {g["kennung"]: g["wert"] for g in zeichnung(p, d)["aus_schnee_wind"]}
        self.assertLess(lasten[d.platten[0].kennung], 0.0)
        self.assertGreater(lasten[f.kennung], 0.0)


class TestWasFehlt(unittest.TestCase):
    """Eine Last ohne Wert hält das System an -- grau, und die Meldung steht bei ihr."""

    def system(self, p, **felder):
        return rahmen(p, lambda s, l: s.stablast(s.lastfaelle[0], l["wand_l"],
                                                 aus={"quelle": "wind", **felder}))

    def geprueft(self, p, s, text):
        (ist, elemente, fehler, unfertig), = meldungen(p, s)
        self.assertIn(text, ist)
        self.assertEqual((elemente, fehler, unfertig), ((s.linien[0].lasten[0].kennung,), False, True))
        self.assertEqual(befund(p, s).ergebnis.faelle, [])
        self.assertEqual(zeichnung(p, s)["aus_schnee_wind"], [])

    def test_noch_nichts_gewaehlt(self):
        p = Projekt(name="P")
        self.geprueft(p, self.system(p), "Noch kein Gebäude")

    def test_das_gebaeude_gibt_es_nicht_mehr(self):
        p = Projekt(name="P")
        self.geprueft(p, self.system(p, gebaeude="v99"), "gibt es nicht mehr")

    def test_das_gebaeude_rechnet_nicht(self):
        p = Projekt(name="P")
        v = halle(p, H_M=2500.0)
        self.geprueft(p, self.system(p, gebaeude=v.kennung), "«Halle» rechnet nicht")

    def test_ohne_wind(self):
        p = Projekt(name="P")
        v = halle(p, wind="ohne")
        self.geprueft(p, self.system(p, gebaeude=v.kennung), "ausgeschaltet")

    def test_eine_richtung_die_die_tabelle_nicht_hat(self):
        p = Projekt(name="P")
        v = halle(p, alpha_1=20.0, alpha_2=20.0)
        gerechnet = {f"{b['phi']:g}" for b in zeichnung(p, v)["wind"]["richtungen"]}
        fehlt = next(phi for phi in ("15", "165", "135", "180") if phi not in gerechnet)
        self.geprueft(p, self.system(p, gebaeude=v.kennung, phi=fehlt), "keinen Wind unter")

    def test_geloescht_wird_es_nicht_solange_eine_last_es_nimmt(self):
        p = Projekt(name="P")
        v = halle(p)
        s = self.system(p, gebaeude=v.kennung)
        self.assertEqual(s.bezuege(), [v.kennung])
        self.assertEqual(p.verweise(v.kennung), [s])
        with self.assertRaises(ProjektFehler):
            p.eintrag_loeschen(v.kennung)


class TestHerleitung(unittest.TestCase):
    def test_die_last_steht_mit_ihrer_herkunft_da(self):
        p = Projekt(name="P")
        v = halle(p)
        rahmen(p, lambda s, l: s.stablast(s.lastfaelle[0], l["dach_l"], aus=aus(v)))
        text = p.rechnen().markdown()
        self.assertIn("Lasten aus Schnee, Wind und Nutzung", text)
        self.assertIn("Halle – Schnee, gleichmässig: Dach links", text)
        self.assertIn("6.30", text)


if __name__ == "__main__":
    unittest.main()
