import pygame

import sys

from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # game init
    pygame.init()
    # setup GUI screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # clock object for tracking game time
    clock = pygame.time.Clock()
    # time since last frame
    dt = 0

    # creating groups of objects
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    # added groups to Player, Asteroids, AsteroidField (spawns asteroids), Shots
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    # create a player in the middle of the screen
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    # create an instance of asteroidfield
    asteroid_field = AsteroidField()

    while True:
        log_state()
        # handling pygame events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # filling GUI with black color
        screen.fill("black")
        # drawing the player

        for member in updatable:
            member.update(dt)

        for member in drawable:
            member.draw(screen)

        for roid in asteroids:
            if roid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit(0)

        for roid in asteroids:
            for shot in shots:
                if roid.collides_with(shot):
                    log_event("asteroid_shot")
                    roid.split()
                    shot.kill()

        # refreshing GUI screen
        pygame.display.flip()
        # freezing game loop (until 1/60 of a second passes)
        dt = clock.tick(60) / 1000 # tick() returns dt in milliseconds
        #print(dt)


if __name__ == "__main__":
    main()
