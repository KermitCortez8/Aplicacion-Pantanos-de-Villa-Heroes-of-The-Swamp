"""Restos de plástico, redes, nube y el derrame del último recorrido."""

import math

import pygame as pg

from .sprites import image
from .widgets import HUD, SIZE
from .world import RULES


class ThreatView:
    def __init__(self):
        self.items = {kind: image(file + ".svg", (100 if kind == "cloud" else 62, 62))
                      for kind, file in (("bag", "bolsa"), ("bottle", "botella"),
                                         ("net", "red"), ("cloud", "nube"))}
        self.net = image("red.svg", (88, 80))
        self.boss = image("derrame.svg", (216, 144))
        self.drop = image("aceite.svg", (46, 46))

    def draw(self, canvas, run, left):
        for item in run.route.threats:
            x = item.x - left
            if item.spent or x < -55 or x > SIZE[0] + 55:
                continue
            sprite = self.items[item.kind]
            if item.kind == "bottle":
                sprite = pg.transform.rotate(sprite, -172 * math.sin(run.elapsed * 2.3 + item.i))
            if item.kind == "bag":
                sprite = pg.transform.rotate(sprite, -14 * math.sin(run.elapsed * 3))
            canvas.blit(sprite, sprite.get_rect(center=(x, item.y + HUD)))
        if run.route.trap:
            canvas.blit(self.net, (run.x - left - 44, run.y + HUD - 72))
        if run.route.slow:
            for i in range(5):
                x = run.x - left + 40 * math.cos(i * 3 + run.elapsed * 4)
                pg.draw.rect(canvas, "#b6fa68", (x, run.y + HUD - i * 12, 5, 5))

    def draw_tide(self, canvas, run, left):
        if not run.tide:
            return
        water = RULES["platforms"]["water"] + HUD
        x = round(SIZE[0] * .8)
        y = water - 133 + round(math.sin(run.elapsed * 3) * 5) + run.tide.phase * 5
        canvas.blit(self.boss, (x - 108, y))
        for i in range(3):
            pg.draw.rect(canvas, "#1b132d", (x - 52 + i * 36, y - 4, 34, 11))
            color = "#ff6941" if i < run.tide.left else "#3e3457"
            pg.draw.rect(canvas, color, (x - 50 + i * 36, y - 2, 30, 7))
        for jet in run.tide.jets:
            x, y = round(jet.x - left), round(jet.y + HUD)
            if jet.warning:
                for h in range(round(jet.top + HUD), water, 15):
                    pg.draw.rect(canvas, "#ffcb68", (x - 2, h, 4, 7))
                pg.draw.rect(canvas, "#ffcb68", (x - 18, water - 5, 36, 5))
            if y < water:
                pg.draw.rect(canvas, "#201530", (x - 16, y, 32, water - y))
                pg.draw.rect(canvas, "#784698", (x - 11, y, 8, water - y))
                canvas.blit(self.drop, (x - 23, y - 15))
