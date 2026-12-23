import os
import tempfile
import unittest
from pathlib import Path

os.environ["SDL_VIDEODRIVER"] = "dummy"
os.environ["SDL_AUDIODRIVER"] = "dummy"
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame as pg

from pantano.desktop.flight import RULES, Hazard
from pantano.desktop.game import Game
from pantano.desktop.records import load_record
from pantano.desktop.widgets import SIZE


class DesktopTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pg.init()
        cls.screen = pg.display.set_mode(SIZE)

    @classmethod
    def tearDownClass(cls):
        pg.quit()

    def test_record_survives_restart(self):
        with tempfile.TemporaryDirectory() as directory:
            record = Path(directory) / "record.txt"
            record.write_text("12", encoding="utf-8")
            self.assertEqual(Game(record).record, 12)

    def test_failed_save_keeps_record_in_memory(self):
        with tempfile.TemporaryDirectory() as directory:
            # El destino es un directorio. La escritura debe fallar incluso como administrador.
            game = Game(Path(directory))
            game.action("start")
            game.update(RULES["countdown"])
            game.flight.elapsed = 5
            game.flight.over = True
            game.update(0.01)
            self.assertEqual(game.record, 5)
            self.assertFalse(game.record_saved)

    def test_scaled_menu_handles_first_bird_and_start(self):
        with tempfile.TemporaryDirectory() as directory:
            game = Game(Path(directory) / "record.txt")
            game.action(2)
            screen = pg.Surface((540, 340))
            game.draw(screen)
            for position in ((85, 180), (159, 256)):
                game.event(pg.event.Event(pg.MOUSEBUTTONDOWN, button=1, pos=position))
            self.assertEqual(game.bird, 0)
            self.assertEqual(game.state, "ready")
            self.assertIsNone(game.scene.action_at((159, 256)))

    def test_desktop_lifecycle(self):
        with tempfile.TemporaryDirectory() as directory:
            record = Path(directory) / "record.txt"
            record.write_text("malformado", encoding="utf-8")
            game = Game(record)
            self.assertEqual(game.record, 0)
            game.draw(self.screen)
            game.key(pg.K_p)
            game.update(RULES["countdown"])
            self.assertEqual(game.state, "playing")
            self.assertEqual(game.flight.elapsed, 0)
            game.update(1.1)
            game.event(pg.event.Event(pg.WINDOWFOCUSLOST))
            game.update(10)
            self.assertEqual(game.state, "paused")
            self.assertAlmostEqual(game.flight.elapsed, 1.1)
            game.key(pg.K_ESCAPE)
            game.update(1)
            game.flight.hazards.append(Hazard(game.flight.x, game.flight.y, 0, 0, "bolsa", 1, 0))
            game.update(0.1)
            self.assertEqual(game.state, "over")
            self.assertEqual(load_record(record), 1.10)
            game.key(pg.K_r)
            self.assertEqual(game.flight.elapsed, 0)
            game.key(pg.K_ESCAPE)
            game.key(pg.K_m)
            for _ in range(3):
                game.key(pg.K_RIGHT)
                game.draw(self.screen)
            self.assertEqual(game.bird, 0)
            self.assertEqual(len(game.scene.art.frames), 12)


if __name__ == "__main__":
    unittest.main()
