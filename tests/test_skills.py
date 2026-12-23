"""Controles, impulso, salto y planeo del modo Plataformas."""

import os
import tempfile
import unittest
from pathlib import Path

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame as pg

from pantano.desktop.game import Game
from pantano.desktop.platforms import PlatformRun
from pantano.desktop.widgets import SIZE


class SkillTests(unittest.TestCase):
    def test_dash_distance_recharge_and_reverse_direction(self):
        for fps in (30, 60, 144):
            run = PlatformRun(1)
            x = run.x
            run.jump()
            run.motion.requested = True
            for _ in range(fps // 4):
                run.advance(1 / fps, 0)
            self.assertAlmostEqual(run.x - x, 138)
            self.assertFalse(run.motion.charged)
            run.motion.requested = True
            run.advance(.1, 0)
            self.assertAlmostEqual(run.x - x, 138)
            run.advance(.5, 0)
            self.assertEqual(run.ground, 1)
            self.assertTrue(run.motion.charged)
            run.motion.requested = True
            run.advance(.05, -1)
            run.advance(.05, 1)
            run.advance(.05, 0)
            self.assertAlmostEqual(run.x, x)
            run.advance(.06, 0)
            run.jump()
            run.advance(.02, 0)
            self.assertLess(run.vy, 0)

    def test_heron_extra_jump_and_pelican_glide(self):
        for bird in (0, 2):
            run = PlatformRun(bird)
            run.motion.requested = True
            run.advance(.01, 0)
            self.assertTrue(run.motion.charged)
            run.jump()
            run.advance(.46, 0)
            y = run.y
            run.motion.requested = True
            run.advance(.25, 0)
            if bird == 0:
                self.assertLess(run.y, y - 50)
            else:
                self.assertEqual(run.vy, 85)
            run.motion.requested = True
            run.advance(.15, 0)
            self.assertGreater(run.vy, 0)
            self.assertFalse(run.motion.charged)
            run.advance(1, 0)
            self.assertTrue(run.motion.charged)

    def test_keyboard_pause_and_retry(self):
        pg.init()
        self.addCleanup(pg.quit)
        screen = pg.display.set_mode(SIZE)
        with tempfile.TemporaryDirectory() as directory:
            game = Game(Path(directory) / "record.txt")
            game.action("platforms")
            game.action(1)
            for key in (pg.K_x,):
                game.action("start")
                game.update(3)
                game.key(pg.K_SPACE)
                game.key(key)
                game.update(.08)
                game.draw(screen)
                self.assertAlmostEqual(game.flight.x, 90 + 920 * .08)
                game.key(pg.K_ESCAPE)
                game.update(2)
                self.assertAlmostEqual(game.flight.motion.active, .07)
                game.key(pg.K_m)
                game.action("start")
                self.assertTrue(game.flight.motion.charged)
                self.assertEqual(game.flight.motion.active, 0)
                game.change("menu")
