"""Efectos cortos independientes de la posición de la pista musical."""

import pygame as pg

from pantano.resources import ASSETS


CLIPS = {
    "jump": "salto", "dash": "impulso", "gold": "premio", "win": "meta",
    "hurt": "golpe", "splash": "agua", "loss": "derrota",
}


class Sounds:
    def __init__(self):
        self.run = None
        self.last = 0
        self.queued = None
        self.clips = {}
        if not pg.mixer.get_init():
            return
        for kind, file in CLIPS.items():
            try:
                clip = pg.mixer.Sound(str(ASSETS / "audio" / (file + ".wav")))
                clip.set_volume(.32 if kind == "win" else .48)
                self.clips[kind] = clip
            except (OSError, pg.error):
                continue

    def play(self, run, enabled):
        if run is not self.run:
            self.run, self.last = run, 0
        channel = None
        for index, kind, *_ in run.fx.events:
            if index > self.last:
                self.last = index
                if enabled and self.clips.get(kind):
                    channel = self.clips[kind].play()
        if enabled and run.over and hasattr(run, "lives"):
            end = self.clips.get("win" if run.lives else "loss")
            if end and channel:
                channel.queue(end)
                self.queued = end
            elif end:
                end.play()

    def stop(self):
        if not pg.mixer.get_init():
            return
        pg.mixer.stop()
        # SDL puede iniciar el clip en cola al detener el sonido anterior.
        if self.queued:
            self.queued.stop()
            self.queued = None
