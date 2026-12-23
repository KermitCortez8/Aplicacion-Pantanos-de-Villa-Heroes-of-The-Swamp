"""Ilustraciones y paneles del modo de plataformas."""

from math import ceil, sin

import pygame as pg

from .dash_view import draw_dash, draw_island
from .platforms import COURSE
from .platform_fx import draw_player, draw_status
from .route_view import draw_trail, draw_enemies
from .sprites import image
from .scenery import Scenery
from .threat_view import ThreatView
from .particles import impact, particles
from .widgets import CENTER, GOLD, HUD, SIZE


class PlatformScene:
    def __init__(self):
        widths = {pad[2] for level in COURSE["levels"] for pad in level["pads"]}
        self.islands = {w: image("islote.svg", (w, 88)) for w in widths}
        self.scenery = Scenery()
        self.threats = ThreatView()
        self.flake = image("pluma.svg", (16, 18))
        self.feather = image("pluma.svg", (50, 56))
        self.badge = image("pluma.svg", (24, 26))
        self.oil = image("aceite.svg", (72, 72))
        self.flag = image("meta.svg", (76, 116))
        self.water = pg.Surface((SIZE[0], COURSE["height"] - COURSE["water"]), pg.SRCALPHA)
        self.water.fill((23, 63, 82, 166))

    def help(self, ui):
        ui.text("Plataformas", CENTER, 208, 48, GOLD)
        for i, line in enumerate([
            "Sigue la flecha, reúne las plumas y llega a la meta.",
            "Avanza con A/D o flechas y salta con Espacio.",
            "Garza · Espacio dos veces y Mayús + dirección.",
            "Pato · X para el dash horizontal.",
            "Pelícano · C para planear o volver a bajar.",
            f"{COURSE['lives']} vidas en total. Pierdes una por golpe o caída.",
            "Salta redes y residuos. La nube verde te frena.",
            "Vence al jefe con las tres plumas con aro.",
        ]):
            ui.text(line, CENTER, 239 + i * 26, 24)
        ui.button("Volver", "menu", CENTER, 472)

    def draw(self, ui, game, frames):
        run = game.flight
        left = run.route.camera(run.x) + impact(run)
        self.scenery.background(ui.canvas, left, run.elapsed)
        self.threats.draw_tide(ui.canvas, run, left)
        y = COURSE["water"] + HUD
        ui.canvas.blit(self.water, (0, y))
        for x in range(0, SIZE[0], 58):
            dy = round(3 * sin(run.elapsed * 3 + x / 58))
            pg.draw.rect(ui.canvas, "#ffc482", (x, y + dy, 34, 3))
            pg.draw.rect(ui.canvas, "#ee916d", (x + 34, y + dy + 3, 24, 3))
            pg.draw.rect(ui.canvas, "#81a5af", (x + 20, y + 17 - dy, 16, 2))
        x, y, w = run.pads[-1]
        ui.canvas.blit(self.flag, (x - left + w // 2 - 10, y + HUD - 116))
        for i, (x, y, w) in enumerate(run.pads):
            x -= left
            if x + w < 0 or x > SIZE[0]:
                continue
            bounce = round(5 * sin(run.motion.landing * 19.635)) if run.ground == i else 0
            draw_island(ui.canvas, self.islands[w], run, i, x, y + HUD + bounce)
            if i in run.remaining:
                bob = 5 * sin(4 * run.elapsed + i)
                if i in run.level.get("boss", {}).get("seals", []):
                    pg.draw.circle(ui.canvas, "#94ffeb", (x + w // 2, y + HUD - 55 + bob), 32, 3)
                ui.canvas.blit(self.feather, (x + w // 2 - 25, y + HUD - 83 + bob))
        draw_enemies(ui.canvas, run, self.oil, left)
        if game.state == "playing":
            draw_dash(ui, run, left)
        draw_player(ui.canvas, run, frames, game.bird, left)
        self.threats.draw(ui.canvas, run, left)
        particles(ui.canvas, run, self.flake, left)
        self.scenery.foreground(ui.canvas, left)
        if game.state == "ready":
            ui.text(str(ceil(game.countdown)), CENTER, 264, 122, GOLD)
            tips = ["Doble salto con Espacio · Dash con Mayús",
                    "Salta con Espacio y acelera con X", "Pulsa C en el aire para planear"]
            ui.text(tips[game.bird], CENTER, 330, 34)
            return
        draw_status(ui, run)
        draw_trail(ui, run)
        ui.canvas.blit(self.badge, (CENTER - 70, 87))
