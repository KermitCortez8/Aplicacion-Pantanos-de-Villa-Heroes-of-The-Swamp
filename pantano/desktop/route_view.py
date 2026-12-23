"""La barra representa la posición del ave y las plumas de todo el recorrido."""

import pygame as pg

from .widgets import CENTER, CREAM, GOLD, HUD, INK, SIZE


def draw_trail(ui, run):
    back, tip, warning = run.route.guidance(run)
    start = CENTER - 190
    scale = 380 / run.route.width
    x = start + round(run.x * scale)
    pg.draw.rect(ui.canvas, "#927487", (start, 119, 380, 3))
    pg.draw.rect(ui.canvas, "#73dbc0", (start, 119, x - start, 3))
    for i in run.level["feathers"]:
        left, _, width = run.pads[i]
        mark = start + round((left + width / 2) * scale)
        color = GOLD if i in run.remaining else "#75d8ba"
        pg.draw.rect(ui.canvas, color, (mark - 3, 117, 6, 7))
    pg.draw.rect(ui.canvas, CREAM, (x - 2, 115, 4, 11))
    sign = -1 if back else 1
    x = CENTER + 13
    pg.draw.line(ui.canvas, GOLD, (x - 7, 100), (x + 7, 100), 3)
    pg.draw.polygon(ui.canvas, GOLD, [(x + 9 * sign, 100), (x, 94), (x, 106)])
    if tip:
        rim = "#ff9654" if warning else "#997786"
        ui.box(pg.Rect(CENTER - 160, 142, 320, 30), INK, rim)
        ui.text(tip, CENTER, 156, 24, CREAM)


def draw_enemies(canvas, run, oil, left):
    for enemy in run.route.enemies:
        x = round(enemy.x - left)
        if x < -44 or x > SIZE[0] + 44:
            continue
        y = round(enemy.y + HUD)
        canvas.blit(oil, (x - 36, y - 38))
        points = [(x, y - 40), (x - 13, y - 54), (x, y - 68), (x + 13, y - 54)]
        pg.draw.polygon(canvas, INK, points)
        pg.draw.polygon(canvas, "#ff8053", points, 2)
        pg.draw.rect(canvas, GOLD, (x - 2, y - 62, 4, 10))
        pg.draw.rect(canvas, GOLD, (x - 2, y - 50, 4, 4))
    if run.route.shield:
        center = (round(run.x - left), round(run.y + HUD - 32))
        pg.draw.circle(canvas, "#a6fff1", center, 49, 4)
