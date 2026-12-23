"""Apoyos de una cara, con aviso y recuperación de islotes frágiles."""

from math import sin

from .world import RULES

COURSE = RULES["platforms"]


def settle(run, dt, dashing):
    next_y = run.y + (run.vy * dt if dashing else run.motion.dy)
    landing = -1
    for i, (x, y, width) in enumerate(run.pads):
        original = run.level["pads"][i]
        if len(original) == 4:
            run.pads[i][1] = original[1] + original[3] * sin(run.elapsed * 2)
        if i in run.sinks and run.elapsed >= run.sinks[i]:
            if run.elapsed < run.sinks[i] + COURSE["resurface"]:
                continue
            del run.sinks[i]
        if abs(run.x - x - width / 2) > width / 2 + 8:
            continue
        top = run.pads[i][1]
        if run.ground == i or (run.y <= y and run.vy >= 0 and next_y >= top):
            next_y = top
            landing = i
            run.vy = 0
            run.grace = COURSE["grace"]
            if i in run.level["fragile"]:
                run.sinks.setdefault(i, run.elapsed + COURSE["sinkAfter"])
    run.y = next_y
    if dashing:
        run.vy = 0
    if landing >= 0:
        run.motion.support(run.ground < 0)
    run.ground = landing


def submerged(run, index):
    return index in run.sinks and run.elapsed >= run.sinks[index]
