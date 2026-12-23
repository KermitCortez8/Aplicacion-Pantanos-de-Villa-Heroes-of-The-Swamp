"""El encuentro final y las colisiones siguen el tiempo de juego."""

import unittest

from pantano.desktop.boss import update_tide
from pantano.desktop.platforms import COURSE, PlatformRun
from pantano.desktop.threats import update_threats


class ThreatTests(unittest.TestCase):
    def setUp(self):
        self.run = PlatformRun()
        self.run.enter(1)

    def collide(self, kind):
        r = self.run
        item = next(e for e in r.route.threats if e.kind == kind)
        item.move(r, 0)
        r.x, r.y = item.x, item.y + 29
        return update_threats(r, 0)

    def test_net_once_and_slow_recovery(self):
        r = self.run
        self.collide("net")
        before = r.x
        r.advance(.3, 1)
        self.assertEqual(r.x, before)
        r.advance(.2, 1)
        self.assertGreater(r.x, before)
        self.collide("net")
        self.assertFalse(r.route.trap)
        self.collide("cloud")
        self.assertEqual(r.route.slow, COURSE["slowTime"])
        r.x = 50
        update_threats(r, 1)
        self.assertFalse(r.route.slow)

    def test_contact_shield_and_restart(self):
        for kind in ("bag", "bottle"):
            self.assertTrue(self.collide(kind))
            self.run.respawn("Golpe")
            self.assertFalse(self.collide(kind))
            self.run.enter(1)
            self.assertFalse(self.run.route.shield)

    def test_phases_warn_and_stop(self):
        r = self.run
        r.enter(2)
        r.x = r.pads[25][0]
        self.assertFalse(update_tide(r))
        for phase, seal in enumerate(r.level["boss"]["seals"]):
            self.assertEqual(r.tide.phase, phase)
            self.assertTrue(r.tide.jets[0].warning)
            r.elapsed += 1.25
            r.x = r.tide.jets[0].x
            r.y = r.tide.jets[0].top + 35
            self.assertTrue(update_tide(r))
            r.checkpoint = seal
            r.respawn()
            r.advance(.01, 0)
            self.assertNotIn(seal, r.remaining)
        self.assertIsNone(r.tide)
        self.assertFalse(r.over)
        self.assertEqual(r.fx.events[-1][1], "win")

    def test_repeated_jumps_do_not_accumulate_particles(self):
        r = self.run
        for _ in range(40):
            r.jump()
            r.advance(1, 0)
        self.assertLessEqual(len(r.fx.events), 16)
        self.assertGreater(r.fx.sequence, 16)
