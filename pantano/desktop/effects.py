"""Eventos breves en el reloj de la simulación, sin depender del refresco."""

from collections import deque


class Effects:
    def __init__(self):
        self.events = deque(maxlen=16)
        self.sequence = 0

    def emit(self, run, kind, x=None, y=None):
        self.sequence += 1
        self.events.append((self.sequence, kind, run.elapsed,
                            run.x if x is None else x, run.y if y is None else y))
