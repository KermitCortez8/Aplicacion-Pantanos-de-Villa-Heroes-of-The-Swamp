"""Impulso direccional común a Vuelo y a la garza de Plataformas."""

from math import hypot

from .world import RULES, clamp

CONFIG = RULES["dash"]


class Dash:
    def __init__(self, platform=False):
        self.platform = platform
        self.delay = CONFIG["platformCooldown" if platform else "flightCooldown"]
        self.active = self.cooldown = self.x = self.y = 0
        self.requested = self.needs_ground = False
        self.pending = 0
        self.aim = None

    @property
    def ready(self):
        return not self.needs_ground and not self.cooldown

    def request(self, dx, dy, facing_left):
        self.requested = False
        dx, dy = self.aim or (dx, dy)
        self.aim = None
        self.vector = dx, dy, facing_left
        self.pending = CONFIG["buffer"]

    def launch(self, run):
        if not self.pending or not self.ready:
            return
        self.pending = 0
        dx, dy, left = self.vector
        if self.platform and not dx:
            if dy > 0 and run.ground >= 0 or dy < 0 and run.y <= RULES["platforms"]["ceiling"]:
                return
        self.start(dx, dy, left)
        run.fx.emit(run, "dash", run.x, run.y - (29 if self.platform else 0))

    def start(self, dx, dy, facing_left):
        self.requested = False
        if not self.ready:
            return
        length = hypot(dx, dy)
        self.x = dx / length if length else (-1 if facing_left else 1)
        self.y = dy / length if length else 0
        self.active = CONFIG["duration"]
        self.cooldown = self.delay
        self.needs_ground = self.platform

    def tick(self, dt, grounded=False):
        self.pending = max(0, self.pending - dt)
        span = min(dt, self.active)
        self.active = self.active - dt if self.active > dt + 1e-9 else 0
        self.cooldown = self.cooldown - dt if self.cooldown > dt + 1e-9 else 0
        if grounded and not self.active:
            self.needs_ground = False
        return span

    def platform_step(self, run, dt):
        span = self.tick(dt, run.ground >= 0)
        if not span:
            return False
        distance = CONFIG["speed"] * span
        if self.x:
            run.facing_left = self.x < 0
        run.x = clamp(run.x + distance * self.x, 18, run.route.width - 18)
        if self.y < 0:
            run.ground = -1
        run.vy = max(RULES["platforms"]["ceiling"] - run.y, self.y * distance) / dt
        run.grace = 0
        run.motion.arc = False
        return True
