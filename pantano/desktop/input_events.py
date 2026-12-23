"""Recuerda la dirección exacta al pulsar incluso si la tecla se suelta en el mismo cuadro."""

import pygame as pg

from .maneuvers import clear_orders


class InputEvents:
    def __init__(self):
        self.held = set()

    def reset(self, run):
        self.held.clear()
        if hasattr(run, "motion"):
            clear_orders(run)
        elif run:
            run.dash.requested = False
            run.dash.pending = 0
            run.dash.aim = None

    def axes(self):
        def down(arrow, letter):
            return int(arrow in self.held or letter in self.held)

        return (down(pg.K_RIGHT, pg.K_d) - down(pg.K_LEFT, pg.K_a),
                down(pg.K_DOWN, pg.K_s) - down(pg.K_UP, pg.K_w))

    def handle(self, game, event):
        if event.type == pg.QUIT:
            game.running = False
        elif event.type == pg.KEYUP:
            self.held.discard(event.key)
        elif event.type == pg.KEYDOWN:
            if getattr(event, "repeat", False):
                return
            self.held.add(event.key)
            if game.state == "playing":
                self.capture(game.flight, event.key)
            game.key(event.key)
        elif event.type == pg.WINDOWFOCUSLOST and game.state in ("playing", "ready"):
            game.change("paused")
        elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            action = game.scene.action_at(event.pos)
            if action is not None:
                game.action(action)

    def capture(self, run, key):
        x, y = self.axes()
        if run.dash and key in (pg.K_LSHIFT, pg.K_RSHIFT):
            run.dash.aim = (x, y) if x or y else None
        if key == pg.K_x and hasattr(run, "motion"):
            run.motion.direction = x
