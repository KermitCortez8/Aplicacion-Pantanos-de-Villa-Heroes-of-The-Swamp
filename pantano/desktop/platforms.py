"""Saltos, apoyos de una sola cara y avance por los tres recorridos."""

from .effects import Effects
from .maneuvers import accept, step_size, clear_orders
from .threats import update_threats
from .collect import collect
from .dash import Dash
from .supports import settle
from .movement import Movement
from .route import Route
from .world import RULES

COURSE = RULES["platforms"]


class PlatformRun:
    def __init__(self, bird=0):
        self.skill = RULES["birds"][bird]["skill"]
        self.fx = Effects()
        self.elapsed, self.over = 0, False
        self.lives = COURSE["lives"]
        self.enter(0)

    def enter(self, index):
        self.wave_start = self.tide = None
        if index:
            self.fx.emit(self, "win", 0, 0)
        self.index = index
        self.level = COURSE["levels"][index]
        self.pads = [list(pad[:3]) for pad in self.level["pads"]]
        self.remaining = set(self.level["feathers"])
        self.route = Route(self.level)
        self.safe = self.checkpoint = 0
        self.sinks = {}
        self.respawn()
        self.route.update(self, 0)

    def respawn(self, reason=""):
        self.route.trap = self.route.slow = 0
        self.route.shield = COURSE["protection"] if reason else 0
        self.route.reason = reason
        if reason and self.checkpoint in self.level["fragile"]:
            self.checkpoint = self.safe
        self.dash = Dash(True) if self.skill["id"] == "leap" else None
        x, self.y, width = self.pads[self.checkpoint]
        self.x = x + width / 2
        self.motion = Movement(self.skill)
        self.vy = 0
        clear_orders(self)
        self.facing_left = self.at_flag = False
        self.ground, self.grace = self.checkpoint, COURSE["grace"]

    @property
    def stage(self):
        return self.index + 1, 1 - len(self.remaining) / len(self.level["feathers"])

    def jump(self):
        if self.dash and (self.dash.active or self.dash.requested and self.dash.ready):
            self.jump_after_dash = COURSE["skillBuffer"]
        elif self.dash and self.ground < 0 and self.grace <= 0 and self.motion.charged:
            self.motion.requested = True
        else:
            self.buffer = COURSE["buffer"]

    def advance(self, seconds, dx, dy=0):
        if self.over:
            return
        accept(self, dx, dy)
        while seconds > 1e-9 and not self.over:
            step = step_size(self, seconds)
            self.step(step, dx)
            seconds -= step

    def step(self, dt, dx):
        self.elapsed += dt
        if self.route.trap:
            self.route.trap = max(0, self.route.trap - dt)
            return
        if self.route.slow:
            dx *= COURSE["slowFactor"]
        dashing = self.dash and self.dash.platform_step(self, dt)
        if not dashing:
            self.motion.move(self, dt, dx)
        settle(self, dt, dashing)
        if self.dash and self.ground >= 0 and not self.dash.active:
            self.dash.needs_ground = False
        landing = self.ground
        hit = "¡Aceite! Salta por encima" if self.route.update(self, dt) else update_threats(self, dt)
        if hit or self.y >= COURSE["water"]:
            self.fx.emit(self, "hurt" if hit else "splash")
            self.lives -= 1
            self.over = self.lives == 0
            if not self.over:
                self.respawn(hit or "¡Al agua! Inténtalo otra vez")
            return
        if landing >= 0:
            self.checkpoint = landing
            if landing not in self.level["fragile"]:
                self.safe = landing
        collect(self)
