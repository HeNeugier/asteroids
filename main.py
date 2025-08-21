import pygame as pg
from constants import *
from player import *


def main():
    pg.init()
    screen = pg.display.set_mode([SCREEN_WIDTH,SCREEN_HEIGHT])
    clock = pg.time.Clock()
    dt = 0

    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    
    # Main gameloop
    while True:
        # Checking for exit
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return

        screen.fill("black")
        player.update(dt)
        player.draw(screen)
        pg.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
