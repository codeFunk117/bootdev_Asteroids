import pygame
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from logger import log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

import sys


def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (updatable, drawable, shots)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    space = AsteroidField()

    while True:
        state = log_state()
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                     return
        screen.fill("black")

        
        updatable.update(dt)
        for d in drawable:
             d.draw(screen)
        player.draw(screen)
        player.update(dt)

        for rock in asteroids:
             if rock.collides_with(player):
                log_event("player_hit")
                print("Game over !")
                sys.exit()

        for item in asteroids:
             for shot in shots:
                if shot.collides_with(item):
                     log_event("asteroid_shot")
                     item.split()
                     shot.kill()

        pygame.display.flip()
        dt = clock.tick(60) / 1000
        

    print(f"Starting Asteroids with pygame version:{pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
