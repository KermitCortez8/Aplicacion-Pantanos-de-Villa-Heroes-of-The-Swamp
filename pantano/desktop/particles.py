"""Destellos, salpicaduras, plumas y celebración en coordenadas de juego."""

from math import sin, cos

import pygame as pg

from .widgets import HUD, SIZE

COLORS = {"jump": ("#fffad5", "#bdf8f7"), "dash": ("#fffdef", "#8eeeff"),
          "hurt": ("#fffaae", "#ff7945"), "splash": ("#bbffff", "#53d5fc"),
          "gold": ("#fff6ac", "#ffbc35"), "win": ("#ffe568", "#95ffe5")}


def impact(run):
    if not run.fx.events:
        return 0
    _, kind, at, _, _ = run.fx.events[-1]
    t = run.elapsed - at
    if kind in ("hurt", "splash") and t < .18:
        return round(5 * (1 - t / .18) * sin(t * 100))
    return 0


def particles(canvas, run, feather, left=0):
    for _, kind, at, x, y in run.fx.events:
        t = run.elapsed - at
        win = kind == "win"
        if t > (1.1 if win else .52):
            continue
        for i in range(60 if win else 13):
            a = i * 2.4
            distance = (9 + 190 * t) * (.5 + i % 4 / 5)
            px = x - left + cos(a) * distance
            py = y + HUD + sin(a) * distance + 150 * t * t
            if kind in ("splash", "jump"):
                py = y + HUD - abs(sin(a)) * distance * 2 + 365 * t * t
            if win:
                px = SIZE[0] * ((i * 37) % 61) / 61
                py = HUD + 20 + i % 9 * 24 + 260 * t * t
            color = COLORS[kind][i % 2]
            if kind == "dash" and i % 3 == 0:
                canvas.blit(feather, (px - 8, py - 9))
            else:
                pg.draw.rect(canvas, color, (px - 2, py - 3, 4, 8))
                if win or kind == "gold":
                    pg.draw.rect(canvas, color, (px - 5, py, 10, 3))
        if kind == "splash":
            w, h = 30 + 220 * t, 8 + 18 * t
            pg.draw.ellipse(canvas, "#aff7ff", (x - left - w / 2, y + HUD - h / 2, w, h), 3)
