"""Selector de partida y vista previa de las aves."""

from math import sin

import pygame as pg

from .widgets import CREAM, GOLD, INK
from .world import RULES

MID = 317
MINT = "#acf0e4"


def draw_modes(ui, platforms):
    pg.draw.rect(ui.canvas, "#52546b", (106, 207, 422, 3))
    for i, (name, key) in enumerate([("Vuelo", "flight"), ("Plataformas", "platforms")]):
        active = platforms == i
        rect = pg.Rect(106 + i * 211, 159, 211, 51)
        ui.text(name, rect.centerx, 183, 32, GOLD if active else CREAM)
        if active:
            pg.draw.rect(ui.canvas, GOLD, (rect.x, 207, rect.w, 4))
        ui.buttons.append((rect, key))
    goal = "Reúne las plumas y alcanza las tres banderas." if platforms else (
        "Esquiva los residuos el mayor tiempo posible."
    )
    ui.text(goal, MID, 234, 24)


def draw_choices(ui, game, art):
    ui.text("Elige tu ave", 155, 271, 25, "#ffebbb")
    for i, portrait in enumerate(art.portraits):
        x = MID + (i - 1) * 146
        rect = pg.Rect(x - 65, 293, 130, 134)
        active = game.bird == i
        pg.draw.rect(ui.canvas, "#57404b" if active else "#303650", rect, border_radius=4)
        pg.draw.rect(ui.canvas, GOLD if active else "#535873", rect, 3, border_radius=4)
        if active:
            pg.draw.rect(ui.canvas, GOLD, (x + 47, 290, 21, 21))
            pg.draw.lines(ui.canvas, INK, False, [(x+51, 300), (x+56, 305), (x+64, 295)], 3)
        y = 333 if game.platforms else 342
        ui.canvas.blit(portrait, portrait.get_rect(center=(x, y)))
        bird = RULES["birds"][i]
        ui.text(bird["name"], x, 383 if game.platforms else 398, 29)
        if game.platforms:
            ui.text(bird["skill"]["label"], x, 408, 21, [MINT, "#ffe79c", "#e5bcff"][i])
        ui.buttons.append((rect, i))


def draw_menu(ui, game, art):
    ui.box(pg.Rect(74, 90, 486, 518))
    ui.text("Elige tu partida", MID, 128, 51)
    draw_modes(ui, game.platforms)
    draw_choices(ui, game, art)
    moves = ["Doble salto con Espacio · Dash con Mayús",
             "Salta con Espacio y acelera con X", "C para planear · Repite C para bajar"]
    move = moves[game.bird] if game.platforms else "Flechas para volar · Mayús + dirección para el dash"
    ui.text(move, MID, 453, 23, MINT)
    ui.button("Jugar", "start", MID, 512, 420, 59, True)
    ui.text("Cómo jugar", MID, 574, 28)
    ui.buttons.append((pg.Rect(MID - 100, 552, 200, 44), "help"))
    sprite = art.previews[game.bird]
    y = 295 + round(8 * sin(pg.time.get_ticks() * .0015))
    ui.canvas.blit(sprite, sprite.get_rect(center=(800, y)))
    ui.text(RULES["birds"][game.bird]["title"], 800, 471, 53, outline=True)
    ui.text("T  Cambiar modo     C  Cambiar ave     P  Jugar", MID, 646, 24, outline=True)
    ui.button("Salir", "quit", 1000, 640, 100, 40)
