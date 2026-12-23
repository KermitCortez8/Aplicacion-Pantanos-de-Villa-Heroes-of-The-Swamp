"""Integración de la altura por tramos de aceleración constante."""

from math import inf

from .world import RULES

COURSE = RULES["platforms"]


def vertical(run, dt, dash):
    edge = COURSE["apexSpeed"]
    v, dy = run.vy, 0
    remaining = dt
    while remaining > 1e-10:
        if run.motion.armed and v >= 0:
            run.motion.begin_glide(dt - remaining)
        glide = run.skill["id"] == "glide" and run.motion.active > 0
        limit = 0 if dash else run.skill["fallSpeed"] if glide else inf
        slow = run.motion.arc and -edge <= v < edge
        gravity = COURSE["gravity"] * (COURSE["apexGravity"] if slow else 1)
        boundary = -edge if v < -edge else 0 if v < 0 else edge if v < edge else inf
        stop = min(limit, boundary)
        if v >= limit:
            dy += limit * remaining
            v = limit
            break
        until = (stop - v) / gravity
        span = min(remaining, until)
        dy += (v + gravity * span / 2) * span
        v = stop if span == until else v + gravity * span
        remaining -= span
    if run.y + dy <= COURSE["ceiling"] and v < 0:
        v = 0
        dy = COURSE["ceiling"] - run.y
    run.vy = v
    return dy
