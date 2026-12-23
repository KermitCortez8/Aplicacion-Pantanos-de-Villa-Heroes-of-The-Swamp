"""Señales de dirección y recarga del impulso y avisos de hundimiento."""

from math import sin

import pygame as pg

from .dash import CONFIG
from .supports import submerged
from .widgets import CREAM, HUD, INK
from .world import RULES


def draw_dash(ui, run, left=0):
    dash = run.dash
    if not dash:
        return
    if dash.active:
        length = min(128, (CONFIG["duration"] - dash.active) * CONFIG["speed"])
        center = pg.Vector2(run.x - left, run.y + HUD - (30 if dash.platform else 0))
        direction = pg.Vector2(dash.x, dash.y)
        side = pg.Vector2(-dash.y, dash.x)
        for i in range(-2, 3):
            point = center + side * (i * 8) - direction * 10
            start = point - direction * length * (1 - abs(i) * .21)
            color = [CREAM, "#90fff2", "#4dbfff"][abs(i)]
            pg.draw.line(ui.canvas, color, start, point, 5)
            pg.draw.line(ui.canvas, color, start - direction * 12, start - direction * 6, 4)
    color = "#99efda" if dash.ready else "#c7adbf"
    ui.box(pg.Rect(238, 18, 145, 44), rim=color)
    ui.text("Mayús · Dash", 311, 34, 24, color)
    pg.draw.rect(ui.canvas, INK, (251, 49, 119, 5))
    fraction = 0 if dash.needs_ground else 1 - dash.cooldown / dash.delay
    pg.draw.rect(ui.canvas, color, (251, 49, int(119 * fraction), 5))


def draw_island(canvas, island, run, i, x, y):
    width = island.get_width()
    if submerged(run, i):
        for mark in range(x + 3, x + width - 6, 16):
            pg.draw.rect(canvas, "#ffddab", (mark, y, 8, 3))
        return
    shaking = i in run.sinks
    dx = round(sin(run.elapsed * 55) * 3) if shaking else 0
    canvas.blit(island, (x + dx, y - 30))
    if i not in run.level["fragile"]:
        return
    color = "#ff513d" if shaking else "#ff9734"
    pg.draw.rect(canvas, color, (x + 3, y + 1, width - 6, 7))
    for mark in range(x + 7, x + width - 8, 15):
        pg.draw.rect(canvas, "#612641", (mark, y + 1, 6, 7))
    if shaking:
        fraction = (run.sinks[i] - run.elapsed) / RULES["platforms"]["sinkAfter"]
        pg.draw.rect(canvas, "#fff4a2", (x, y - 4, round(width * fraction), 4))
