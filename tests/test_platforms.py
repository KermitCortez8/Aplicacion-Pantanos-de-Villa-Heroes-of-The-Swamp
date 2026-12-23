"""Recorridos completos con la misma entrada que ofrece el teclado."""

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
from pantano.desktop.records import load_record
from pantano.desktop.widgets import SIZE


class PlatformTests(unittest.TestCase):
    def test_complete_all_routes(self):
        for fps in (30, 60, 144):
            run = PlatformRun()
            visited = set()
            for _ in range(80 * fps):
                visited.add(run.stage[0])
                target = min(run.checkpoint + 1, len(run.pads) - 1)
                x, _, width = run.pads[target]
                delta = x + width / 2 - run.x
                if 0 <= run.ground < target:
                    run.jump()
                dx = 0 if abs(delta) <= 160 / fps else (1 if delta > 0 else -1)
                run.advance(1 / fps, dx)
                if run.over:
                    break
            self.assertEqual(visited, {1, 2, 3})
            self.assertGreater(run.elapsed, 50)
            self.assertTrue(run.over)
            self.assertFalse(run.remaining)

    def test_water_and_incomplete_flag(self):
        run = PlatformRun()
        run.jump()
        run.advance(.65, 1)
        run.advance(.15, 0)
        run.advance(.32, 1)
        run.advance(.6, 0)
        self.assertEqual(run.ground, 1)
        self.assertEqual(len(run.remaining), 7)
        run.checkpoint = len(run.pads) - 1
        run.respawn()
        run.advance(.1, 0)
        self.assertTrue(run.at_flag)
        self.assertEqual(run.index, 0)

    def test_desktop_selection_pause_retry_and_best_time(self):
        pg.init()
        self.addCleanup(pg.quit)
        screen = pg.display.set_mode(SIZE)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "record.txt"
            path.write_text("34", encoding="utf-8")
            game = Game(path)
            game.draw(screen)
            game.event(pg.event.Event(pg.MOUSEBUTTONDOWN, button=1, pos=(423, 184)))
            self.assertTrue(game.platforms)
            game.key(pg.K_p)
            game.update(3)
            game.key(pg.K_SPACE)
            game.update(.1)
            self.assertLess(game.flight.vy, 0)
            game.draw(screen)
            game.key(pg.K_ESCAPE)
            game.update(1)
            self.assertAlmostEqual(game.flight.elapsed, .1)
            game.key(pg.K_p)
            game.update(1)
            for seconds in (30, 20, 22):
                game.flight.elapsed = seconds
                game.flight.over = True
                game.update(.1)
                self.assertEqual(game.state, "over")
                game.key(pg.K_r)
                self.assertEqual(game.flight.elapsed, 0)
                self.assertEqual(game.flight.index, 0)
                game.update(3)
            self.assertEqual(load_record(path.with_name("plataformas-marea.txt")), 20)
            game.key(pg.K_ESCAPE)
            game.key(pg.K_m)
            game.key(pg.K_t)
            self.assertEqual(game.record, 34)
            self.assertEqual(load_record(path), 34)
