"""Posiciones de los manchones, objetivos y cámara en coordenadas del mundo."""

from dataclasses import dataclass
from math import sin

from .threats import Obstacle, caution
from .world import RULES, WIDTH, clamp

COURSE = RULES["platforms"]


@dataclass
class Enemy:
    origin: float
    base: float
    phase: int
    jumping: bool
    x: float = 0
    y: float = 0

    def move(self, elapsed):
        wave = sin(elapsed * 2.7 + self.phase)
        self.x = self.origin + (7 if self.jumping else 23) * wave
        if self.jumping:
            self.y = self.base + 12 - 88 * max(0, wave)
        else:
            self.y = self.base - 22 + 6 * sin(elapsed * 5 + self.phase)


class Route:
    def __init__(self, level):
        pads = level["pads"]
        self.width = pads[-1][0] + pads[-1][2]
        self.shield = 0
        self.reason = ""
        self.slow = self.trap = 0
        self.threats = [Obstacle(kind, i, pads)
                        for kind, indices in level.get("threats", {}).items() for i in indices]
        self.enemies = []
        for kind in ("patrols", "jumpers"):
            for i in level[kind]:
                a, b = pads[i], pads[i + 1]
                origin = (a[0] + a[2] + b[0]) / 2
                self.enemies.append(Enemy(origin, max(a[1], b[1]), i, kind == "jumpers"))

    def update(self, run, dt):
        self.shield = max(0, self.shield - dt)
        hit = False
        for enemy in self.enemies:
            enemy.move(run.elapsed)
            dx, dy = run.x - enemy.x, run.y - 29 - enemy.y
            if dx * dx + dy * dy < COURSE["hitRadius"] ** 2:
                hit = True
        return hit and self.shield == 0

    def camera(self, x):
        return round(clamp(x - WIDTH * .4, 0, self.width - WIDTH))

    def guidance(self, run):
        goal = min(run.remaining, default=len(run.pads) - 1)
        x, _, width = run.pads[goal]
        back = bool(run.remaining) and run.x > x + width / 2 + 38
        direction = -1 if back else 1
        enemy = any(0 < (e.x - run.x) * direction < 230 for e in self.enemies)
        hazard = caution(run, direction)
        tip = ""
        if self.shield:
            tip = self.reason
        elif run.ground in run.level["fragile"]:
            tip = "¡Se hunde! Salta ya"
        elif run.tide or self.trap or self.slow:
            tip = hazard
        elif run.ground >= 0 and run.ground + direction in run.level["fragile"]:
            tip = "¡Cuidado con las franjas!"
        elif hazard:
            tip = hazard
        elif enemy:
            tip = "Salta sobre el aceite"
        elif back:
            tip = "Vuelve por la pluma"
        elif not run.remaining:
            tip = "¡A la bandera!"
        elif run.checkpoint == 0:
            tip = run.level["intro"]
        return back, tip, bool(hazard) or enemy or self.shield > 0
