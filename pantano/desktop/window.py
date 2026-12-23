"""Ventana redimensionable y reloj de la edición de escritorio."""

import pygame as pg

from .game import Game
from .widgets import SIZE


def main():
    pg.init()
    try:
        screen = pg.display.set_mode(SIZE, pg.RESIZABLE)
        pg.display.set_caption("Héroes del Pantano")
        game = Game()
        pg.display.set_icon(game.scene.art.portraits[0])
        clock = pg.time.Clock()
        while game.running:
            seconds = min(clock.tick(60) / 1000, 0.1)
            for event in pg.event.get():
                game.event(event)
            game.update(seconds)
            game.draw(screen)
            pg.display.flip()
    finally:
        pg.quit()


if __name__ == "__main__":
    main()
