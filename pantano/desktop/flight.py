"""Simulación en segundos. No necesita ventana, audio ni Pygame."""

import math
import random

from .effects import Effects
from .dash import Dash, CONFIG
from .hazards import Hazard, create_hazard
from .world import HEIGHT, RULES, WIDTH, clamp


class Flight:
    def __init__(self, rng=None):
        self.rng = rng or random.Random()
        self.x, self.y = WIDTH / 2, HEIGHT / 2
        self.facing_left = False
        self.fx = Effects()
        self.dash = Dash()
        self.elapsed = 0.0
        self.next_spawn = 0.0
        self.hazards: list[Hazard] = []
        self.over = False
        self.unlocked = sum(item["at"] == 0 for item in RULES["hazards"])

    def spawn(self):
        difficulty = min(1, self.elapsed / RULES["rampSeconds"])
        interval = RULES["spawnInterval"]
        self.next_spawn += interval + difficulty * (RULES["minInterval"] - interval)
        if len(self.hazards) >= RULES["maxHazards"]:
            return

        types = RULES["hazards"]
        if self.unlocked < len(types) and self.elapsed >= types[self.unlocked]["at"]:
            item = types[self.unlocked]
            self.unlocked += 1
        else:
            item = types[self.rng.randrange(self.unlocked)]
        hazard = create_hazard(self.rng, item["id"], self.x, self.y, difficulty)
        self.hazards.append(hazard)

    def advance(self, seconds, dx=0, dy=0):
        """Limita el paso para detectar choques incluso en fotogramas lentos."""
        if self.dash.requested and not self.over:
            self.dash.request(dx, dy, self.facing_left)
        while seconds > 1e-9 and not self.over:
            self.dash.launch(self)
            dt = min(seconds, 1 / 120, self.dash.cooldown or math.inf)
            seconds -= dt
            self.elapsed += dt
            span = self.dash.tick(dt)
            if span:
                self.move(self.dash.x, self.dash.y, span * CONFIG["speed"])
            if dt > span:
                self.move(dx, dy, (dt - span) * RULES["speed"])
            if self.elapsed >= self.next_spawn:
                self.spawn()
            self._advance_hazards(dt)

    def move(self, dx, dy, distance):
        step = distance / max(1, math.hypot(dx, dy))
        margin = RULES["birdSize"] / 2
        self.x = clamp(self.x + dx * step, margin, WIDTH - margin)
        self.y = clamp(self.y + dy * step, margin, HEIGHT - margin)
        if dx:
            self.facing_left = dx < 0

    def _advance_hazards(self, dt):
        for index in range(len(self.hazards) - 1, -1, -1):
            item = self.hazards[index]
            if not item.advance(dt):
                continue
            if item.outside():
                self.hazards.pop(index)
            elif item.hits(self.x, self.y):
                self.over = True
                return
