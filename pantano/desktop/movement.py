"""Trayectoria y habilidades exclusivas de Plataformas."""

from .trajectory import vertical
from .world import RULES, clamp

COURSE = RULES["platforms"]


class Movement:
    def __init__(self, skill):
        self.skill = skill
        self.charged = True
        self.active = self.cooldown = self.landing = 0
        self.requested = self.arc = self.armed = False
        self.direction = self.pending = 0

    def begin_glide(self, offset):
        self.armed = False
        self.active = self.skill["duration"] + offset

    def activate(self, run, grounded):
        self.requested = False
        if self.skill["id"] == "glide" and (self.active or self.armed):
            self.charged = self.armed
            self.armed = False
            self.active = 0
            return
        if not self.charged or (grounded and self.skill["id"] != "dash"):
            return
        self.charged = False
        if self.skill["id"] == "glide" and run.vy < 0:
            self.armed = True
            return
        if self.skill["id"] == "dash" and self.direction:
            run.facing_left = self.direction < 0
            self.direction = 0
        if self.skill["id"] == "dash":
            run.fx.emit(run, "dash", run.x, run.y - 29)
        self.active = self.skill["duration"]
        self.cooldown = self.skill.get("cooldown", 0)
        if self.skill["id"] == "leap":
            run.fx.emit(run, "jump")
            run.vy = min(run.vy, -self.skill["power"])
            self.arc = True
            run.buffer = run.grace = 0

    def move(self, run, dt, dx):
        kind = self.skill["id"]
        if dx and not (self.active and kind == "dash"):
            run.facing_left = dx < 0
        if run.buffer > 0 and run.grace > 0:
            run.fx.emit(run, "jump")
            run.vy = -COURSE["jump"]
            run.buffer = run.grace = 0
            run.ground = -1
            self.arc = True
        if self.requested:
            self.pending = COURSE["skillBuffer"] if kind == "dash" else 0
            self.activate(run, run.ground >= 0)
        elif self.pending and self.charged:
            self.activate(run, run.ground >= 0)
        self.pending = 0 if self.active else max(0, self.pending - dt)
        if not self.pending:
            self.direction = 0
        dash = min(dt, self.active) if kind == "dash" else 0
        travel = dash * self.skill["speed"] if dash else 0
        x = run.x + (-travel if run.facing_left else travel) + dx * COURSE["speed"] * (dt - dash)
        run.x = clamp(x, 18, run.route.width - 18)
        self.dy = vertical(run, dt, dash)
        self.active = self.active - dt if self.active > dt + 1e-9 else 0
        self.cooldown = self.cooldown - dt if self.cooldown > dt + 1e-9 else 0
        self.landing = max(0, self.landing - dt)
        if not dash:
            run.grace -= dt
        run.buffer -= dt

    def support(self, landed):
        self.armed = False
        if landed:
            self.landing = 0.16
        self.arc = False
        if self.skill["id"] != "dash":
            self.active = 0
        if not self.cooldown:
            self.charged = True
