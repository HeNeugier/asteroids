import pygame as pg
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField


def main():
    pg.init()
    screen = pg.display.set_mode([SCREEN_WIDTH,SCREEN_HEIGHT])
    clock = pg.time.Clock()
    dt = 0
    
    # Create some groups to hold objects
    updateable = pg.sprite.Group()
    drawable = pg.sprite.Group()
    asteroids = pg.sprite.Group()

    # Assign members to the groups
    Player.containers = (updateable, drawable)
    Asteroid.containers = (updateable, drawable, asteroids)
    AsteroidField.containers = (updateable)

    ast_field = AsteroidField()
    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)

    # Main gameloop
    while True:
        # Checking for exit
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return

        screen.fill("black")
        updateable.update(dt)

        # Check player collision
        for asteroid in asteroids:
            if player.collision_check(asteroid):
                sys.exit("Game over!")
        
        for entry in drawable:
            entry.draw(screen)

        pg.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
