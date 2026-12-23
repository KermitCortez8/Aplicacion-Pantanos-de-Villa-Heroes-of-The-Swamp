"""Señales para anticipar el aterrizaje y reconocer cada maniobra."""

import pygame as pg

from .supports import submerged
from .widgets import CENTER, CREAM, GOLD, HUD, INK


def draw_status(ui, run):
    title = run.level["name"]
    total = len(run.level["feathers"])
    ui.box(pg.Rect(CENTER - 206, 82, 412, 50))
    ui.text(title, CENTER - 133, 99, 26)
    ui.text(f"{total - len(run.remaining)}/{total}", CENTER - 23, 99, 26, GOLD)
    active = run.motion.active
    color = GOLD if active or run.motion.armed else "#99efda" if run.motion.charged else "#c7adbf"
    pg.draw.rect(ui.canvas, color, (CENTER + 28, 88, 33, 24), border_radius=3)
    ui.text(run.skill["key"], CENTER + 44, 99, 20, INK)
    name = "Al caer" if run.motion.armed else run.skill["name"]
    if active and run.skill["id"] == "glide":
        name = "Bajar"
    ui.text(name, CENTER + 120, 99, 25, color)
    border = 0 if active or run.motion.charged else 2
    pg.draw.circle(ui.canvas, color, (CENTER + 185, 100), 5, border)


def shadow(canvas, run, left):
    surfaces = [y for i, (x, y, w) in enumerate(run.pads)
                if y >= run.y and x - 8 <= run.x <= x + w + 8 and not submerged(run, i)]
    if surfaces:
        y = min(surfaces)
        radius = max(9, 26 - (y - run.y) * .07)
        pg.draw.ellipse(canvas, "#482740", (run.x - left - radius, y + HUD - 3, radius * 2, 8))


def streaks(canvas, run, sprite, top, left):
    x, y = run.x - left, run.y + HUD
    direction = -1 if run.facing_left else 1
    progress = 1 - run.motion.active / run.skill["duration"]
    if run.skill["id"] == "dash":
        ghost = sprite.copy()
        for i in (3, 2, 1):
            distance = min(1, progress * 3) * i * 23
            ghost.set_alpha(round(255 * (.48 - i * .11)))
            canvas.blit(ghost, (x - 44 - direction * distance, top))
            start = x - (42 + distance) * direction
            end = start + (25 + i * 4) * direction
            pg.draw.line(canvas, CREAM, (start, y - 11 - i * 11), (end, y - 11 - i * 11), 3)
    elif run.skill["id"] == "leap":
        for side in (-1, 1):
            pg.draw.rect(canvas, GOLD, (x + side * (18 + progress * 14), y - 9 + progress * 26, 4, 18))
            pg.draw.rect(canvas, GOLD, (x + side * (8 + progress * 8), y + 3 + progress * 18, 3, 9))
    else:
        for i in range(3):
            start = x - direction * (53 + (progress * 120 + 8 * i) % 22)
            h = y - 16 - i * 10
            pg.draw.line(canvas, "#a3fff0", (start, h), (start + direction * 28, h), 3)


def draw_player(canvas, run, frames, bird, left):
    gliding = run.motion.active and run.skill["id"] == "glide"
    frame = int(run.elapsed * 6) % 2 if run.ground < 0 and not gliding else 0
    if run.vy < -300 and not gliding:
        frame = 1
    sprite = frames[bird, frame, run.facing_left]
    top = run.y + HUD - (58 if frame else 74)
    shadow(canvas, run, left)
    if run.motion.active:
        streaks(canvas, run, sprite, top, left)
    if run.motion.landing:
        spread = 1 - run.motion.landing / .16
        for side in (-1, 1):
            x = run.x - left + side * (20 + spread * 26)
            pg.draw.rect(canvas, GOLD, (x, run.y + HUD - 6 - 9 * spread, 5, 4))
            pg.draw.rect(canvas, CREAM, (x + 10 * side, run.y + HUD - 4 - 4 * spread, 4, 3))
    angle = max(-9, min(10, -run.vy / 54)) * (-1 if run.facing_left else 1)
    if angle:
        sprite = pg.transform.rotate(sprite, angle)
    canvas.blit(sprite, sprite.get_rect(center=(run.x - left, top + 44)))
