"""Daño, fin de partida y recuperación del intento de escritorio."""

import os
import tempfile
import unittest
from pathlib import Path

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame as pg

from pantano.desktop.game import Game
from pantano.desktop.platforms import COURSE, PlatformRun
from pantano.desktop.widgets import CENTER, SIZE


class HealthTests(unittest.TestCase):
    def test_hit_and_next_level(self):
        run = PlatformRun()
        run.checkpoint = 3
        run.respawn()
        run.advance(.3, 1)
        self.assertEqual(run.lives, 2)
        self.assertEqual(run.fx.events[-1][1], "hurt")
        run.advance(.3, 1)
        self.assertEqual(run.lives, 2)
        run.remaining.clear()
        run.checkpoint = len(run.pads) - 1
        run.respawn()
        run.advance(.05, 0)
        self.assertEqual((run.index, run.lives), (1, 2))

    def test_loss_and_retry(self):
        pg.init()
        self.addCleanup(pg.quit)
        screen = pg.display.set_mode(SIZE)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "plataformas-marea.txt"
            path.write_text("98.00", encoding="utf8")
            game = Game(path.with_name("record.txt"))
            game.action("platforms")
            game.action("start")
            game.update(3)
            run = game.flight
            run.remaining.discard(1)
            for lives in (2, 1, 0):
                run.ground, run.y = -1, COURSE["water"]
                game.update(.05)
                game.draw(screen)
                self.assertEqual(run.lives, lives)
                self.assertNotIn(1, run.remaining)
                self.assertEqual(game.state, "playing" if lives else "over")
            self.assertGreaterEqual(run.y, COURSE["water"])
            self.assertEqual([e[1] for e in run.fx.events], ["splash"] * 3)
            self.assertFalse(game.music.active)
            self.assertEqual(game.record, 98)
            self.assertEqual(path.read_text(encoding="utf8"), "98.00")
            self.assertEqual(game.scene.action_at((CENTER, 474)), "menu")
            elapsed = run.elapsed
            game.update(.1)
            self.assertEqual(run.elapsed, elapsed)
            game.key(pg.K_r)
            self.assertEqual(game.flight.lives, 3)
            self.assertEqual(game.flight.elapsed, 0)
            self.assertTrue(game.music.active)
            self.assertFalse(pg.mixer.get_busy())
