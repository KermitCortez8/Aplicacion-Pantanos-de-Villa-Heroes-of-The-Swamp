"""Comprueba la precisión en el motor de escritorio sin abrir una ventana."""

import unittest

import pygame as pg

from pantano.desktop.flight import Flight
from pantano.desktop.input_events import InputEvents
from pantano.desktop.platforms import PlatformRun


def advance(run, seconds, fps, dx=0):
    while seconds > 1e-9:
        step = min(1 / fps, seconds)
        run.advance(step, dx)
        seconds -= step


class PrecisionTests(unittest.TestCase):
    def test_jump_and_dash_at_different_rates(self):
        heights = []
        for fps in (30, 60, 90, 120, 144, 240):
            run = PlatformRun()
            run.jump()
            advance(run, .44, fps)
            run.jump()
            advance(run, .3, fps)
            heights.append(run.y)
            run.y = 240
            x = run.x
            run.dash.requested = True
            advance(run, .25, fps, 1)
            self.assertAlmostEqual(run.x - x, 168 + .09 * 310)
        self.assertAlmostEqual(min(heights), max(heights))

    def test_glide_waits_for_descent_and_can_be_cut(self):
        run = PlatformRun(2)
        run.jump()
        run.motion.requested = True
        run.advance(.37, 0)
        self.assertTrue(run.motion.armed)
        run.advance(.08, 0)
        self.assertGreater(run.motion.active, .87)
        run.motion.requested = True
        run.advance(.03, 0)
        self.assertFalse(run.motion.active or run.motion.charged)
        run.motion.requested = True
        run.advance(.05, 0)
        self.assertGreater(run.vy, 85)

    def test_held_direction_on_press_and_recharge_buffer(self):
        for gap in (.06, .12):
            run = Flight()
            run.next_spawn = float("inf")
            run.dash.requested = True
            run.advance(1.8 - gap, 1)
            x = run.x
            events = InputEvents()
            events.held.add(pg.K_LEFT)
            events.capture(run, pg.K_LSHIFT)
            events.held.clear()
            run.dash.requested = True
            run.advance(gap + .16)
            self.assertAlmostEqual(run.x - x, -168 if gap < .09 else 0)

    def test_duck_locks_direction_at_press(self):
        run = PlatformRun(1)
        events = InputEvents()
        events.held.add(pg.K_LEFT)
        events.capture(run, pg.K_x)
        run.motion.requested = True
        run.advance(.05, 1)
        self.assertAlmostEqual(run.x, 90 - 46)

    def test_heron_combos(self):
        run = PlatformRun()
        run.dash.requested = True
        run.advance(.01, 0, 1)
        self.assertTrue(run.dash.ready)
        run.dash.requested = True
        run.advance(.11, 0, -1)
        run.jump()
        run.advance(.07, 0)
        self.assertLess(run.vy, 0)
        self.assertFalse(run.motion.charged)
