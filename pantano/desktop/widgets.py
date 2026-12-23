"""Superficie de dibujo, coordenadas y controles de la interfaz de escritorio."""

import pygame as pg

from pantano.resources import ASSETS
from .world import HEIGHT, WIDTH

HUD = 80
SIZE = (WIDTH, HEIGHT + HUD)
CENTER = WIDTH // 2
INK, PLUM, CREAM, GOLD = "#15182c", "#1c2139", "#fff7da", "#ffda63"


class Widgets:
    def __init__(self):
        self.fonts = {}
        self.buttons = []
        self.canvas = pg.Surface(SIZE)
        self.viewport = self.canvas.get_rect()
        self.shade = pg.Surface(SIZE, pg.SRCALPHA)
        self.shade.fill((28, 16, 38, 150))

    def local_point(self, position):
        x, y = position
        rect = self.viewport
        return ((x - rect.x) * WIDTH / rect.width, (y - rect.y) * SIZE[1] / rect.height)

    def action_at(self, position):
        point = self.local_point(position)
        for rect, action in self.buttons:
            if rect.collidepoint(point):
                return action
        return None

    def text(self, label, x, y, size=32, color=CREAM, outline=False):
        if size not in self.fonts:
            self.fonts[size] = pg.font.Font(ASSETS / "fonts" / "Jersey10-Regular.ttf", size)
        face = self.fonts[size]
        surface = face.render(label, True, color)
        rect = surface.get_rect(center=(x, y))
        if color != INK:
            shadow = face.render(label, True, INK)
            offsets = [(-3, 0), (3, 0), (0, -3), (0, 4)] if outline else [(0, 2)]
            for offset in offsets:
                self.canvas.blit(shadow, rect.move(offset))
        self.canvas.blit(surface, rect)

    def box(self, rect, color=PLUM, rim="#61637a"):
        pg.draw.rect(self.canvas, INK, rect.inflate(8, 8).move(0, 3), border_radius=5)
        pg.draw.rect(self.canvas, INK, rect.inflate(8, 8), border_radius=5)
        pg.draw.rect(self.canvas, color, rect, border_radius=3)
        pg.draw.rect(self.canvas, rim, rect, 3, border_radius=3)

    def button(self, label, action, x, y, w=245, h=47, main=False):
        rect = pg.Rect(0, 0, w, h)
        rect.center = (x, y)
        if main:
            self.box(rect, GOLD, "#fff0a5")
            pg.draw.rect(self.canvas, "#e88937", (rect.left, rect.bottom - 5, w, 5))
        else:
            self.box(rect)
        self.text(label, x, y - 2, 40 if main else 28, INK if main else CREAM)
        self.buttons.append((rect, action))

    def present(self, screen):
        self.viewport = self.canvas.get_rect().fit(screen.get_rect())
        screen.fill(INK)
        if self.viewport.size == SIZE:
            screen.blit(self.canvas, self.viewport)
        else:
            screen.blit(pg.transform.scale(self.canvas, self.viewport.size), self.viewport)
