"""Residuos con movimiento y consecuencias distintas al contacto."""

from math import hypot, sin

from .maneuvers import clear_orders
from .boss import update_tide
from .world import RULES, clamp

COURSE = RULES["platforms"]
LABELS = {"bag": "¡Bolsa! Salta por encima", "bottle": "¡Botella! Salta por encima",
          "net": "Salta sobre la red", "cloud": "Evita la nube verde"}


class Obstacle:
    def __init__(self, kind, i, pads):
        self.kind, self.i = kind, i
        a, b = pads[i:i + 2]
        self.x = self.origin = (a[0] + a[2] + b[0]) / 2
        self.y = self.base = max(a[1], b[1]) - 19
        self.spent = False

    def move(self, run, dt):
        wave = sin(run.elapsed * 2.3 + self.i)
        if self.kind == "bag":
            target = clamp(run.x, self.origin - 30, self.origin + 30)
            self.x += clamp(target - self.x, -dt * 62, dt * 62)
            self.y = self.base - 8 + 13 * wave
        elif self.kind == "bottle":
            x, y, w = run.pads[self.i]
            self.x = x + w / 2 + max(44, w / 2 + wave * 12)
            self.y = y - 21
        elif self.kind == "cloud":
            self.x = self.origin + wave * 34
            self.y = self.base - 8 + 10 * wave


def update_threats(run, dt):
    route = run.route
    route.slow = max(0, route.slow - dt)
    if update_tide(run) and not route.shield:
        return "¡Petróleo! Salta el chorro"
    for item in route.threats:
        if item.spent:
            continue
        item.move(run, dt)
        radius = 47 if item.kind == "cloud" else 33
        if route.shield or hypot(run.x - item.x, run.y - 29 - item.y) >= radius:
            continue
        if item.kind == "net":
            clear_orders(run)
            item.spent = True
            route.trap = COURSE["trapTime"]
        elif item.kind == "cloud":
            route.slow = COURSE["slowTime"]
        else:
            return LABELS[item.kind]
    return ""


def caution(run, sign):
    if run.route.trap:
        return "¡Enredado! La red se rompe"
    if run.route.slow:
        return "Nube · Movimiento lento"
    if run.tide:
        return f"La Mancha · {run.tide.left} / 3 · ¡Salta los chorros!"
    for item in run.route.threats:
        if not item.spent and 0 < (item.x - run.x) * sign < 245:
            return LABELS[item.kind]
    return ""
