"""
Ein ebenes System im Raum (:func:`opencivil.stabwerk.eben.im_raum`, Umbau
3.13, 2026-12-11): jedes Feld der Ebene kommt an. Bekommt die Ebene ein
Feld, das die Übertragung nicht kennt, wird der Test rot -- sonst fiele es
still weg, und die Ebene rechnete ohne es.
"""

import dataclasses
import unittest

from opencivil.stabwerk import eben, modell
from opencivil.stabwerk.art import EBENE
from opencivil.stabwerk.modell import FEST, Kombination, Lastart, Lastfall, feder

#: Je Richtung im Raum die der Ebene -- umgekehrt wie in :func:`eben.im_raum`.
RICHTUNG_IN_DER_EBENE = {
    modell.Richtung.SENKRECHT: eben.Lastrichtung.SENKRECHT,
    modell.Richtung.X: eben.Lastrichtung.WAAGRECHT,
    modell.Richtung.QUER_Z: eben.Lastrichtung.QUER,
    modell.Richtung.LAENGS: eben.Lastrichtung.LAENGS,
}

#: Je Klasse der Ebene und Feld, wie man es aus dem Gegenstück im Raum zurückliest.
UEBERTRAGUNG = {
    eben.Knoten: {"name": lambda r: r.name, "x": lambda r: r.x, "z": lambda r: r.z},
    eben.Lager: {"name": lambda r: r.name, "knoten": lambda r: r.knoten, "x": lambda r: r.x,
                 "z": lambda r: r.z, "phi": lambda r: r.phi_y},
    eben.Stab: {"name": lambda r: r.name, "a": lambda r: r.a, "b": lambda r: r.b,
                "EA": lambda r: r.EA, "EI": lambda r: r.EI_y, "traegt": lambda r: r.traegt,
                "gelenk_a": lambda r: r.gelenk_a, "gelenk_b": lambda r: r.gelenk_b,
                "quer": lambda r: r.quer_z, "laengs": lambda r: r.laengs},
    eben.Stablast: {"stab": lambda r: r.stab, "art": lambda r: r.art,
                    "wert_a": lambda r: r.wert_a, "wert_b": lambda r: r.wert_b,
                    "richtung": lambda r: RICHTUNG_IN_DER_EBENE[r.richtung],
                    "von": lambda r: r.von, "bis": lambda r: r.bis,
                    "projiziert": lambda r: r.projiziert},
    eben.Knotenlast: {"knoten": lambda r: r.knoten, "Fx": lambda r: r.F[0],
                      "Fz": lambda r: r.F[2], "M": lambda r: -r.M[1]},
    eben.Lagerverschiebung: {"knoten": lambda r: r.knoten, "ux": lambda r: r.u[0],
                             "uz": lambda r: r.u[2], "phi": lambda r: -r.phi[1]},
    eben.System: {"knoten": lambda r: len(r.knoten), "staebe": lambda r: len(r.staebe),
                  "lager": lambda r: len(r.lager), "lastfaelle": lambda r: len(r.lastfaelle),
                  "kombinationen": lambda r: r.kombinationen},
}

KNOTEN = eben.Knoten("K2", 3.0, -1.5)
LAGER = eben.Lager("A", "K2", x=FEST, z=feder(2e6), phi=feder(5e4))
STAB = eben.Stab("S1", "K1", "K2", EA=4e9, EI=3e7, traegt=False, gelenk_a=True, gelenk_b=True,
                 quer=feder(1e5), laengs=FEST)
STABLAST = eben.Stablast("S1", Lastart.EINZELLAST, 2e3, 4e3, eben.Lastrichtung.WAAGRECHT,
                         von=0.5, bis=2.0, projiziert=True)
KNOTENLAST = eben.Knotenlast("K2", Fx=1e3, Fz=-2e3, M=3e3)
VERSCHIEBUNG = eben.Lagerverschiebung("K2", ux=1e-3, uz=-2e-3, phi=3e-3)
KOMBINATION = Kombination("K", {"G": 1.35})
SYSTEM = eben.System(knoten=[eben.Knoten("K1", 0.0, 0.0), KNOTEN], staebe=[STAB],
                     lager=[LAGER], lastfaelle=[Lastfall("G", [STABLAST, KNOTENLAST, VERSCHIEBUNG])],
                     kombinationen=[KOMBINATION])


def _im_raum():
    """Je Klasse der Ebene ihr Beispiel und sein Gegenstück im Raum."""
    raum = eben.im_raum(SYSTEM)
    stablast, knotenlast, verschiebung = raum.lastfaelle[0].lasten
    return {eben.Knoten: (KNOTEN, raum.knoten[1]), eben.Lager: (LAGER, raum.lager[0]),
            eben.Stab: (STAB, raum.staebe[0]), eben.Stablast: (STABLAST, stablast),
            eben.Knotenlast: (KNOTENLAST, knotenlast),
            eben.Lagerverschiebung: (VERSCHIEBUNG, verschiebung), eben.System: (SYSTEM, raum)}


def _in_der_ebene(klasse, feld, wert):
    """Was der Test am Gegenstück erwartet: bei der Liste eines Systems ihre Länge."""
    return len(wert) if klasse is eben.System and feld != "kombinationen" else wert


class TestImRaum(unittest.TestCase):

    def test_jede_klasse_hat_ihre_uebertragung(self):
        klassen = {k for k in vars(eben).values()
                   if dataclasses.is_dataclass(k) and k.__module__ == eben.__name__}
        self.assertEqual(klassen, set(UEBERTRAGUNG))

    def test_jedes_feld_kommt_an(self):
        for klasse, (ebenes, raeumliches) in _im_raum().items():
            for feld in dataclasses.fields(klasse):
                with self.subTest(klasse=klasse.__name__, feld=feld.name):
                    self.assertIn(feld.name, UEBERTRAGUNG[klasse], "die Übertragung kennt es nicht")
                    wert = getattr(ebenes, feld.name)
                    # Ein Wert wie die Vorgabe kaeme auch an, wenn das Feld wegfiele.
                    if feld.default is not dataclasses.MISSING:
                        self.assertNotEqual(wert, feld.default, "das Beispiel hat die Vorgabe")
                    if feld.default_factory is not dataclasses.MISSING:
                        self.assertTrue(wert, "das Beispiel hat die Vorgabe")
                    self.assertEqual(UEBERTRAGUNG[klasse][feld.name](raeumliches),
                                     _in_der_ebene(klasse, feld.name, wert))

    def test_was_die_ebene_nicht_kennt_bleibt_null(self):
        raum = _im_raum()
        knoten = raum[eben.Knoten][1]
        self.assertEqual(knoten.y, 0.0)
        stab = raum[eben.Stab][1]
        self.assertEqual((stab.EI_z, stab.GI_T, stab.drehung), (0.0, 0.0, 0.0))
        self.assertTrue(stab.quer_y.frei)
        lager = raum[eben.Lager][1]
        self.assertTrue(all(h.frei for h in (lager.y, lager.phi_x, lager.phi_z)))
        last = raum[eben.Knotenlast][1]
        self.assertEqual((last.F[1], last.M[0], last.M[2]), (0.0, 0.0, 0.0))

    def test_ein_moment_auf_dem_stab_dreht_um_y_des_stabs(self):
        moment = eben.Stablast("S1", Lastart.MOMENT, 5e3, richtung=eben.Lastrichtung.QUER)
        raum = eben.im_raum(eben.System(lastfaelle=[Lastfall("G", [moment])]))
        self.assertIs(raum.lastfaelle[0].lasten[0].richtung, modell.Richtung.QUER_Y)

    def test_die_art_der_ebene_rechnet_so(self):
        self.assertIs(EBENE.im_raum, eben.im_raum)


if __name__ == "__main__":
    unittest.main()
