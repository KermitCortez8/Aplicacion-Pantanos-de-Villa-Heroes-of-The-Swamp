"""Composición de las pantallas a partir del estado de la partida."""

import pygame as pg

from .health import HealthView
from .menu import draw_menu
from .world import RULES, TYPES, WIDTH
from .records import clock_text
from .clock import draw_clock
from .sprites import Sprites
from .particles import particles
from .platform_scene import PlatformScene
from .widgets import CENTER, GOLD, Widgets


class Scene:
    def __init__(self):
        self.ui = Widgets()
        self.art = Sprites()
        self.route = PlatformScene()
        self.health = HealthView()

    def clear_buttons(self):
        self.ui.buttons.clear()

    def action_at(self, position):
        return self.ui.action_at(position)

    def local_point(self, position):
        return self.ui.local_point(position)

    def draw_panel(self, game):
        ui = self.ui
        ui.canvas.blit(ui.shade, (0, 0))
        ui.box(pg.Rect(CENTER - 270, 155, 540, 370))
        if game.state == "help" and game.platforms:
            return self.route.help(ui)
        if game.state == "help":
            ui.text("Cómo jugar", CENTER, 210, 48, GOLD)
            for i, (kind, item) in enumerate(TYPES.items()):
                x = CENTER + (i - 2) * 84
                ui.canvas.blit(self.art.samples[kind], (x - 18, 246))
                label = str(item["at"]) + " s" if item["at"] else "Inicio"
                ui.text(label, x, 298, 24, GOLD)
            ui.text("Usa las flechas, WASD o arrastra el ratón.", CENTER, 337, 27)
            ui.text("Mayús + dirección para esquivar los residuos.", CENTER, 369, 25)
            ui.text("Esc para pausar. V para el sonido.", CENTER, 402, 25)
            ui.button("Volver", "menu", CENTER, 459)
            return
        paused = game.state == "paused"
        if game.platforms and not paused and game.flight.lives == 0:
            return self.health.defeat(ui, game.flight)
        title = "¡Ruta completada!" if game.platforms else "Fin del vuelo"
        ui.text("En pausa" if paused else title, CENTER, 220, 50, GOLD)
        ui.text(clock_text(game.flight.elapsed), CENTER, 292, 64)
        if game.platforms and not paused:
            for i in range(3):
                t = max(0, (pg.time.get_ticks() - game.finished_at) / 1000 - i * .1)
                y = 167 + max(0, 15 - t * 60) - (5 if i == 1 else 0)
                ui.canvas.blit(self.route.badge, (CENTER - 48 + i * 36, y))
        if game.record_saved:
            mode = "Plataformas" if game.platforms else "Vuelo"
            ui.text(f"{mode} · {RULES['birds'][game.bird]['name']}", CENTER, 344, 27, "#acf0e4")
        else:
            ui.text("Récord disponible solo en esta sesión", CENTER, 345, 24)
        ui.button("Continuar" if paused else "Reintentar", "resume" if paused else "start",
                    CENTER, 396, 275, 56, True)
        ui.button("Volver al menú", "menu", CENTER, 467, 275)

    def draw(self, screen, game):
        ui = self.ui
        ui.buttons.clear()
        ui.canvas.blit(self.art.background, (-65, 0))
        ui.box(pg.Rect(23, 18, 194, 44))
        if game.platforms and game.state in ("playing", "ready"):
            self.health.draw(ui, game.flight)
        else:
            mark = "--:--.--" if game.platforms and not game.record else clock_text(game.record)
            ui.text("Récord " + mark, 120, 39, 27, GOLD)
        if game.state == "menu":
            draw_menu(ui, game, self.art)
        if game.state in ("playing", "ready"):
            if game.platforms:
                self.route.draw(ui, game, self.art.frames)
            else:
                self.route.scenery.background(ui.canvas, 0, game.flight.elapsed)
                self.art.draw_flight(ui, game)
                particles(ui.canvas, game.flight, self.route.flake)
            draw_clock(ui, game.flight.elapsed, getattr(game.flight, "stage", None))
            ui.button("Pausa", "paused", WIDTH - 222, 40, 96, 44)
        if game.state in ("over", "paused", "help"):
            self.draw_panel(game)
        elif game.music.available:
            label = "Silenciar" if game.music.enabled else "Activar audio"
            ui.button(label, "sound", WIDTH - 90, 40, 136, 44)
        ui.present(screen)
