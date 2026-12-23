"""Capas de paisaje con distinta velocidad respecto de la cámara."""

from .sprites import image
from .widgets import HUD, SIZE


class Scenery:
    def __init__(self):
        self.clouds = image("nubes.svg", (940, 100))
        self.clouds.set_alpha(115)
        self.hills = image("sierra.svg", (960, 130))
        self.hills.set_alpha(49)
        self.grass = image("juncos.svg", (440, 68))

    @staticmethod
    def tile(canvas, sprite, y, shift):
        width = sprite.get_width()
        for x in range(-(round(shift) % width), SIZE[0], width):
            canvas.blit(sprite, (x, y))

    def background(self, canvas, left, elapsed):
        self.tile(canvas, self.clouds, HUD + 84, left * .12 + elapsed * 9)
        self.tile(canvas, self.hills, HUD + 177, left * .24)

    def foreground(self, canvas, left):
        self.tile(canvas, self.grass, SIZE[1] - 67, left * 1.28)
