"""Indicador de vidas y resultado de una ruta interrumpida."""

from .records import clock_text
from .sprites import image
from .widgets import CENTER, GOLD
from .world import RULES


class HealthView:
    def __init__(self):
        self.heart = image("vida.svg", (30, 26))
        self.empty = self.heart.copy()
        self.empty.set_alpha(60)
        self.broken = image("derrota.svg", (80, 64))

    def draw(self, ui, run):
        ui.text("Vidas", 66, 39, 27, GOLD)
        for i in range(RULES["platforms"]["lives"]):
            icon = self.heart if i < run.lives else self.empty
            ui.canvas.blit(icon, (97 + i * 35, 27))

    def defeat(self, ui, run):
        ui.canvas.blit(self.broken, (CENTER - 40, 166))
        ui.text("Fin de partida", CENTER, 250, 51, "#ff9387")
        ui.text(clock_text(run.elapsed), CENTER, 295, 48)
        ui.text("Sin corazones · " + run.level["name"], CENTER, 331, 27, GOLD)
        total = len(run.level["feathers"])
        collected = total - len(run.remaining)
        ui.text(f"Plumas del nivel: {collected} de {total}", CENTER, 358, 24, "#aceee2")
        ui.button("Reintentar", "start", CENTER, 410, 275, 52, True)
        ui.button("Volver al menú", "menu", CENTER, 474, 275)
