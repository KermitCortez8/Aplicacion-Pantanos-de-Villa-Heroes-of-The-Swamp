"""Comprueba la orientación, el camino de vuelta y los enemigos del humedal."""

import tempfile
import unittest
from pathlib import Path

from pantano.desktop.platforms import PlatformRun
from pantano.desktop.records import RecordBook
from pantano.desktop.world import WIDTH


class RouteTests(unittest.TestCase):
    def test_recover_missing_feathers(self):
        for index in range(3):
            run = PlatformRun()
            run.enter(index)
            self.assertEqual(len(run.route.enemies), [4, 6, 9][index])
            self.assertEqual(len(run.remaining), 8 + 3 * index)
            run.checkpoint = len(run.pads) - 1
            run.respawn()
            self.assertTrue(run.route.guidance(run)[0])
            self.assertEqual(run.route.camera(run.x), run.route.width - WIDTH)
            for _ in range(2400):
                if run.ground == 0:
                    break
                if run.ground > 0:
                    run.jump()
                x, _, width = run.pads[run.checkpoint - 1]
                delta = x + width / 2 - run.x
                dx = 0 if abs(delta) < 2.65 else (1 if delta > 0 else -1)
                run.advance(1 / 60, dx)
            self.assertEqual(run.ground, 0)
            self.assertFalse(run.remaining)
            self.assertEqual(run.route.camera(run.x), 0)

    def test_oil_impact_and_shield(self):
        run = PlatformRun()
        run.checkpoint = 3
        run.remaining.difference_update({1, 2})
        run.respawn()
        self.assertTrue(run.route.guidance(run)[2])
        run.advance(.3, 1)
        self.assertGreater(run.route.shield, 1)
        self.assertIn("Aceite", run.route.reason)
        self.assertEqual(run.checkpoint, 3)
        self.assertEqual(len(run.remaining), 6)
        enemy = run.route.enemies[0]
        run.x, run.y = enemy.x, enemy.y + 29
        self.assertFalse(run.route.update(run, 0))
        self.assertTrue(run.route.update(run, 1.25))
        run.enter(1)
        self.assertFalse(run.route.shield)
        jumper = next(e for e in run.route.enemies if e.jumping)
        y = jumper.y
        run.advance(.4, 0)
        self.assertNotEqual(jumper.y, y)

    def test_keep_previous_short_course_record(self):
        with tempfile.TemporaryDirectory() as directory:
            old = Path(directory) / "plataformas.txt"
            old.write_text("14.50", encoding="utf8")
            records = RecordBook(Path(directory) / "record.txt")
            self.assertEqual(records.marks[True], (0, True))
            self.assertEqual(records.finish(True, 70), (70, True))
            self.assertEqual(old.read_text(encoding="utf8"), "14.50")
