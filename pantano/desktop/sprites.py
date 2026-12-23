"""Carga de ilustraciones y representación del ave, los avisos y los residuos."""

import math

import pygame as pg

from pantano.resources import ASSETS
from .dash_view import draw_dash
from .world import HEIGHT, RULES, TYPES, WIDTH, clamp, sprite_size
from .widgets import CENTER, GOLD, HUD, INK, SIZE


def image(name, size):
    original = pg.image.load(ASSETS / "art" / name).convert_alpha()
    return pg.transform.smoothscale(original, size)


class Sprites:
    def __init__(self):
        self.background = image("pantanos.png", (1210, SIZE[1])).convert()
        self.previews = []
        self.portraits = []
        self.frames = {}
        self.load_birds()
        self.obstacles = {}
        self.samples = {}
        for name in TYPES:
            side = sprite_size(name)
            self.obstacles[name] = image(name + ".svg", (side, side))
            self.samples[name] = image(name + ".svg", (36, 36))

    def load_birds(self):
        sheet = pg.image.load(ASSETS / "art" / "aves.png").convert_alpha()
        side = RULES["birdSize"]
        for bird in range(len(RULES["birds"])):
            for frame in (0, 1):
                cell = sheet.subsurface(bird * 512, frame * 512, 512, 512)
                if frame == 0:
                    self.portraits.append(pg.transform.smoothscale(cell, (88, 88)))
                    self.previews.append(pg.transform.smoothscale(cell, (306, 306)))
                sprite = pg.transform.smoothscale(cell, (side, side))
                self.frames[bird, frame, False] = sprite
                self.frames[bird, frame, True] = pg.transform.flip(sprite, True, False)

    def draw_warning(self, canvas, item):
        x = clamp(item.x, 20, WIDTH - 20)
        y = clamp(item.y, 20, HEIGHT - 20) + HUD
        direction = pg.Vector2(0, 1).rotate(item.edge * 90)
        side = direction.rotate(90) * 13
        origin = pg.Vector2(x, y)
        base = origin - direction * 9
        points = [origin + direction * 12, base + side, base - side]
        pg.draw.polygon(canvas, "#ff4935", points)
        pg.draw.polygon(canvas, INK, points, 3)

    def draw_flight(self, ui, game):
        flight = game.flight
        if game.state == "ready":
            ui.text(str(math.ceil(game.countdown)), CENTER, 316, 138, GOLD)
            ui.text("Mayús + dirección para esquivar", CENTER, 401, 40)
            return
        for item in flight.hazards:
            if item.warning > 0:
                self.draw_warning(ui.canvas, item)
            else:
                spin = TYPES[item.kind]["spin"]
                angle = spin * flight.elapsed if spin else 0.23 * math.sin(4 * flight.elapsed)
                sprite = pg.transform.rotate(self.obstacles[item.kind], -math.degrees(angle))
                ui.canvas.blit(sprite, sprite.get_rect(center=(item.x, item.y + HUD)))
        draw_dash(ui, flight)
        frame = int(flight.elapsed * 5) % 2
        sprite = self.frames[game.bird, frame, flight.facing_left]
        center = (flight.x, flight.y + HUD + (10 if frame else -6))
        ui.canvas.blit(sprite, sprite.get_rect(center=center))
