"""Transiciones de partida, audio y resultados de escritorio."""

import pygame as pg

from .input_events import InputEvents
from .controls import direction, key_action, play_key
from .flight import Flight
from .platforms import PlatformRun
from .world import RULES
from .music import Music
from .sounds import Sounds
from .records import RECORD, RecordBook
from .scene import Scene


class Game:
    def __init__(self, record_path=RECORD):
        self.platforms = False
        self.records = RecordBook(record_path)
        self.record, self.record_saved = self.records.marks[self.platforms]
        self.running = True
        self.state = "menu"
        self.bird = 0
        self.flight = None
        self.countdown = 0
        self.inputs = InputEvents()
        self.scene = Scene()
        self.sounds = Sounds()
        self.music = Music.soundtrack()

    def change(self, state):
        if state != "playing":
            self.inputs.reset(self.flight)
        self.state = state
        self.scene.clear_buttons()
        self.sounds.stop()
        if state == "paused":
            self.music.pause()
        elif state in ("over", "menu"):
            self.music.stop()

    def action(self, name):
        if isinstance(name, int):
            self.bird = name % len(RULES["birds"])
        elif name in ("platforms", "flight", "toggle") and self.state == "menu":
            self.platforms = not self.platforms if name == "toggle" else name == "platforms"
            self.record, self.record_saved = self.records.marks[self.platforms]
        elif name == "start":
            self.flight = PlatformRun(self.bird) if self.platforms else Flight()
            self.countdown = RULES["countdown"]
            self.change("ready")
            self.music.start()
        elif name == "resume":
            self.countdown = max(1, self.countdown)
            self.change("ready")
            self.music.resume()
        elif name == "sound":
            self.music.toggle()
            self.sounds.stop()
        elif name == "quit":
            self.running = False
        else:
            self.change(name)

    def key(self, key):
        if self.state == "playing" and play_key(self.flight, key, self.platforms):
            return
        action = key_action(key, self.state, self.bird, self.music.available)
        if action is not None:
            self.action(action)

    def event(self, event):
        self.inputs.handle(self, event)

    def update(self, seconds):
        if self.state == "ready":
            self.countdown -= seconds
            if self.countdown <= 0:
                self.change("playing")
            return
        if self.state != "playing":
            return
        dx, dy = direction(self.scene, self.flight, seconds, self.platforms)
        self.flight.advance(seconds, dx, dy)
        if self.flight.over:
            self.finish()
        self.sounds.play(self.flight, self.music.enabled)

    def finish(self):
        self.finished_at = pg.time.get_ticks()
        self.change("over")
        if self.platforms and self.flight.lives == 0:
            return
        self.record, self.record_saved = self.records.finish(self.platforms, self.flight.elapsed)

    def draw(self, screen):
        self.scene.draw(screen, self)
