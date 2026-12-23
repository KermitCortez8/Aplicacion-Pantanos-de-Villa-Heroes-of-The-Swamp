"""Comprueba el impulso, su dirección y las superficies temporales."""

import math
import unittest

import pygame as pg

from pantano.desktop.controls import play_key
from pantano.desktop.flight import Flight, Hazard
from pantano.desktop.platforms import PlatformRun
from pantano.desktop.supports import submerged


class DashTests(unittest.TestCase):
    def test_all_directions(self):
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                distance = math.hypot(dx, dy)
                if not distance:
                    continue
                flight = Flight()
                flight.next_spawn = math.inf
                route = PlatformRun()
                route.x, route.y, route.ground = 1870, 248, -1
                for run in (flight, route):
                    x, y = run.x, run.y
                    self.assertTrue(play_key(run, pg.K_LSHIFT, run is route))
                    run.advance(.06, dx, dy)
                    run.advance(.10, -dx, -dy)
                    self.assertAlmostEqual(run.x - x, dx * 168 / distance)
                    self.assertAlmostEqual(run.y - y, dy * 168 / distance)
                    self.assertFalse(run.dash.ready)

    def test_heron_can_leap_after_dash(self):
        run = PlatformRun()
        play_key(run, pg.K_RSHIFT, True)
        run.advance(.16, 0, -1)
        self.assertTrue(run.motion.charged)
        play_key(run, pg.K_SPACE, True)
        run.advance(.1, 0)
        self.assertLess(run.vy, 0)
        self.assertFalse(run.motion.charged)
        run.advance(1.2, 0)
        self.assertTrue(run.motion.charged and run.dash.ready)

    def test_flight_cooldown_and_collision(self):
        flight = Flight()
        flight.next_spawn = math.inf
        flight.dash.requested = True
        flight.advance(.16, 1, 0)
        flight.dash.requested = True
        flight.advance(.2)
        self.assertAlmostEqual(flight.x, 708)
        flight.advance(1.44)
        self.assertTrue(flight.dash.ready)
        flight.hazards.append(Hazard(805, 300, 0, 0, "bolsa", 1, 0))
        flight.dash.requested = True
        flight.advance(.16, 1, 0)
        self.assertTrue(flight.over)

    def test_platform_controls_are_distinct(self):
        for bird, key in [(0, pg.K_LSHIFT), (1, pg.K_x), (2, pg.K_c)]:
            run = PlatformRun(bird)
            for other in (pg.K_LSHIFT, pg.K_x, pg.K_c):
                self.assertEqual(play_key(run, other, True), key == other)

    def test_fragile_support(self):
        run = PlatformRun()
        run.safe = run.checkpoint = 5
        run.respawn()
        run.jump()
        run.advance(.64, 1)
        run.advance(.25, 0)
        self.assertEqual(run.ground, 6)
        feathers = run.remaining.copy()
        run.advance(1.1, 0)
        self.assertTrue(submerged(run, 6))
        run.advance(.7, 0)
        self.assertEqual(run.checkpoint, 5)
        self.assertEqual(run.remaining, feathers)
        run.advance(2, 0)
        self.assertFalse(submerged(run, 6))
