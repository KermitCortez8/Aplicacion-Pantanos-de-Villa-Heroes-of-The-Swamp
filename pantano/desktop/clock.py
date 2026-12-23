"""Cronómetro de vuelo y avance al próximo hito de dificultad."""

import pygame as pg

from .records import clock_text, score_time
from .widgets import CENTER, CREAM, GOLD, INK
from .world import stage_at


def stopwatch(canvas, x, y):
    pg.draw.circle(canvas, GOLD, (x, y), 12, 3)
    pg.draw.rect(canvas, GOLD, (x - 4, y - 17, 8, 3))
    pg.draw.rect(canvas, GOLD, (x - 1, y - 14, 3, 4))
    pg.draw.rect(canvas, GOLD, (x + 8, y - 12, 4, 4))
    pg.draw.lines(canvas, CREAM, False, [(x, y - 6), (x, y), (x + 4, y + 3)], 2)


def draw_clock(ui, elapsed, stage=None):
    level, progress = stage or stage_at(score_time(elapsed))
    ui.box(pg.Rect(CENTER - 136, 14, 272, 52), rim="#c68653")
    stopwatch(ui.canvas, CENTER - 108, 40)
    whole, fraction = clock_text(elapsed).split(".")
    x = CENTER - 72
    for character in whole:
        ui.text(character, x, 38, 40)
        x += 14 if character == ":" else 18
    ui.text("." + fraction, x + 13, 41, 31, GOLD)
    pg.draw.rect(ui.canvas, "#735170", (CENTER + 47, 24, 2, 31))
    ui.text(f"NIVEL {level}", CENTER + 91, 32, 22, GOLD)
    bar = pg.Rect(CENTER + 62, 48, 58, 5)
    pg.draw.rect(ui.canvas, INK, bar)
    bar.width = round(bar.width * progress)
    pg.draw.rect(ui.canvas, GOLD, bar)
