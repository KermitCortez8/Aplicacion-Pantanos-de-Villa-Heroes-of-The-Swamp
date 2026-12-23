import random
import unittest

from pantano.desktop.flight import HEIGHT, RULES, WIDTH, Flight, Hazard


class FlightTests(unittest.TestCase):
    def test_motion(self):
        for rate in (30, 60, 144):
            game = Flight(random.Random(0))
            for _ in range(rate):
                game.advance(1 / rate, 1, 0)
            self.assertAlmostEqual(game.elapsed, 1)
            self.assertAlmostEqual(game.x, WIDTH / 2 + RULES["speed"])

    def test_warning_and_collision(self):
        game = Flight()
        game.hazards.append(Hazard(WIDTH / 2, HEIGHT / 2, 0, 0, "llanta", 0))
        game.advance(0.3)
        self.assertFalse(game.over)
        game.advance(0.5)
        self.assertTrue(game.over)
        elapsed = game.elapsed
        game.advance(10)
        self.assertEqual(game.elapsed, elapsed)
