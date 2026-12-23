"""Traducción del teclado y el ratón a acciones y dirección de vuelo."""

import pygame as pg

from .world import RULES
from .widgets import HUD

PAUSE = {pg.K_ESCAPE: "paused", pg.K_p: "paused"}
SHORTCUTS = {
    "menu": {
        pg.K_p: "start", pg.K_RETURN: "start", pg.K_SPACE: "start", pg.K_i: "help",
        pg.K_t: "toggle",
    },
    "help": {pg.K_ESCAPE: "menu", pg.K_RETURN: "menu", pg.K_b: "menu"},
    "ready": PAUSE,
    "playing": PAUSE,
    "paused": {pg.K_ESCAPE: "resume", pg.K_p: "resume", pg.K_RETURN: "resume", pg.K_m: "menu"},
    "over": {
        pg.K_RETURN: "start", pg.K_r: "start", pg.K_SPACE: "start",
        pg.K_m: "menu", pg.K_ESCAPE: "menu",
    },
}


def key_action(key, state, bird, sound_available):
    if key == pg.K_q:
        return "quit"
    if key == pg.K_v and sound_available:
        return "sound"
    if state == "menu":
        if key in (pg.K_LEFT, pg.K_UP):
            return bird - 1
        if key in (pg.K_c, pg.K_RIGHT, pg.K_DOWN):
            return bird + 1
    return SHORTCUTS[state].get(key)


def direction(scene, flight, seconds, platforms=False):
    if not platforms and pg.mouse.get_pressed()[0]:
        x, y = scene.local_point(pg.mouse.get_pos())
        if y >= HUD:
            step = max(1, RULES["speed"] * seconds)
            return (x - flight.x) / step, (y - HUD - flight.y) / step

    keys = pg.key.get_pressed()
    dx = int(keys[pg.K_RIGHT] or keys[pg.K_d]) - int(keys[pg.K_LEFT] or keys[pg.K_a])
    dy = int(keys[pg.K_DOWN] or keys[pg.K_s]) - int(keys[pg.K_UP] or keys[pg.K_w])
    return dx, dy


def play_key(run, key, platforms):
    if run.dash and key in (pg.K_LSHIFT, pg.K_RSHIFT):
        run.dash.requested = True
        return True
    if not platforms:
        return False
    kind = run.skill["id"]
    if key == pg.K_SPACE or (kind != "leap" and key in (pg.K_UP, pg.K_w)):
        run.jump()
        return True
    if (kind == "dash" and key == pg.K_x) or (kind == "glide" and key == pg.K_c):
        run.motion.requested = True
        return True
    return False
