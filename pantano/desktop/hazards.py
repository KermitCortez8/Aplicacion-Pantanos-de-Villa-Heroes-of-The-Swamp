"""Movimiento y colisión de los residuos, independientes del dibujo."""

import math
from dataclasses import dataclass

from .world import HEIGHT, RULES, TYPES, WIDTH, clamp, sprite_size


@dataclass
class Hazard:
    x: float
    y: float
    vx: float
    vy: float
    kind: str
    edge: int
    warning: float = RULES["warning"]

    def advance(self, dt):
        if self.warning > 0:
            self.warning -= dt
            return False
        self.x += self.vx * dt
        self.y += self.vy * dt
        return True

    def outside(self):
        r = sprite_size(self.kind) / 2
        return not (-r <= self.x <= WIDTH + r and -r <= self.y <= HEIGHT + r)

    def hits(self, bird_x, bird_y):
        radius = sprite_size(self.kind) * TYPES[self.kind]["radius"]
        distance = math.hypot(self.x - bird_x, self.y - bird_y)
        return distance < RULES["birdRadius"] + radius


def create_hazard(rng, kind, bird_x, bird_y, difficulty):
    r = sprite_size(kind) / 2
    edge = rng.randrange(4)
    if edge in (0, 2):
        x = rng.uniform(r, WIDTH - r)
        y = -r if edge == 0 else HEIGHT + r
    else:
        x = WIDTH + r if edge == 1 else -r
        y = rng.uniform(r, HEIGHT - r)

    spread = 0 if rng.random() < 0.42 else 0.28
    tx = clamp(bird_x + rng.uniform(-spread, spread) * WIDTH, r, WIDTH - r)
    ty = clamp(bird_y + rng.uniform(-spread, spread) * HEIGHT, r, HEIGHT - r)
    factor = 1 + difficulty * RULES["speedGain"] + rng.random() * RULES["speedVariation"]
    speed = RULES["hazardSpeed"] * factor * TYPES[kind]["speed"]
    ratio = speed / math.hypot(tx - x, ty - y)
    return Hazard(x, y, (tx - x) * ratio, (ty - y) * ratio, kind, edge)
