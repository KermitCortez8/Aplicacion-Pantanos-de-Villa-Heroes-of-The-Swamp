"""Umbrales, ritmo y tiempo registrado de la edición nativa."""

import random
import tempfile
import unittest
from pathlib import Path

from pantano.desktop.flight import Flight
from pantano.desktop.records import clock_text, load_record, save_record, score_time
from pantano.desktop.world import RULES, stage_at


class ProgressionTests(unittest.TestCase):
    def test_clock(self):
        self.assertEqual(clock_text(59.999), "00:59.99")
        self.assertEqual(clock_text(60), "01:00.00")
        self.assertEqual(clock_text(64.9), "01:04.90")
        self.assertEqual(score_time(1.159), 1.15)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "record.txt"
            path.write_text("12", encoding="utf-8")
            self.assertEqual(clock_text(load_record(path)), "00:12.00")
            save_record(path, 12.019)
            self.assertEqual(load_record(path), 12.01)
            path.write_text("nan", encoding="utf-8")
            self.assertEqual(load_record(path), 0)

    def test_levels(self):
        game = Flight(random.Random(2))
        levels = [(15, "botella"), (35, "lata"), (60, "bidon")]
        for level, (at, kind) in enumerate(levels, start=2):
            game.elapsed = at - 0.01
            game.spawn()
            self.assertNotEqual(game.hazards[-1].kind, kind)
            self.assertEqual(stage_at(game.elapsed)[0], level - 1)
            game.elapsed = at
            game.spawn()
            self.assertEqual(game.hazards[-1].kind, kind)
            self.assertEqual(game.hazards[-1].warning, RULES["warning"])
            self.assertEqual(stage_at(at), (level, 0))
        self.assertEqual(stage_at(200), (4, 1))
        self.assertEqual(Flight().unlocked, 2)

    def test_spawn_rate_and_cap(self):
        game = Flight(random.Random(3))
        for at, interval in [(0, 1.35), (50, 1.035), (100, 0.72), (150, 0.72)]:
            game.elapsed = game.next_spawn = at
            game.spawn()
            self.assertAlmostEqual(game.next_spawn - at, interval)
        for _ in range(20):
            game.spawn()
        self.assertEqual(len(game.hazards), RULES["maxHazards"])
        self.assertGreater(game.next_spawn, game.elapsed)
