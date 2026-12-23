"""La posición de la pista pertenece a un solo intento."""

import pygame as pg

from pantano.resources import ASSETS


class Music:
    def __init__(self, mixer):
        self.mixer = mixer
        self.enabled = self.available
        self.active = False
        self.started = False

    @property
    def available(self):
        return self.mixer is not None

    @classmethod
    def soundtrack(cls):
        return cls.load(ASSETS / "audio" / "humedal.mp3")

    @classmethod
    def load(cls, path):
        if not pg.mixer.get_init():
            return cls(None)
        try:
            pg.mixer.music.load(str(path))
            pg.mixer.music.set_volume(0.24)
        except (pg.error, OSError):
            return cls(None)
        return cls(pg.mixer.music)

    def _sync(self):
        if not self.available:
            return
        try:
            if self.active and self.enabled:
                if self.started:
                    self.mixer.unpause()
                else:
                    self.mixer.play(-1)
                    self.started = True
            elif self.started:
                self.mixer.pause()
        except pg.error:
            self.mixer = None
            self.enabled = False

    def start(self):
        self.started = False
        self.resume()

    def pause(self):
        self.active = False
        self._sync()

    def resume(self):
        self.active = True
        self._sync()

    def stop(self):
        self.active = False
        if self.available and self.started:
            try:
                self.mixer.stop()
            except pg.error:
                self.mixer = None
                self.enabled = False
        self.started = False

    def toggle(self):
        self.enabled = not self.enabled
        self._sync()
