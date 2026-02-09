# import packages
import pygame
import sys
from Asteroid import Asteroid
# modules

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from Asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


    # start pygame
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable  = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)

    Shot.containers = (shots, updatable, drawable)

    AsteroidField.containers = (updatable)

    Player.containers = (updatable, drawable)

    field = AsteroidField()
    
    player = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))

    while 1 != 0:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for things in drawable:
            things.draw(screen)
        for astroid in asteroids:
            if astroid.collides_with(player):
                log_event("player_hit")
                print("game over!")
                sys.exit()
        for astroid in asteroids:
            for bullet in shots:
                if astroid.collides_with(bullet):
                    log_event("asteroid_shot")
                    bullet.kill()
                    astroid.split()


        #frame
        pygame.display.flip()
        delta_time = clock.tick(60)
        dt = delta_time / 1000


        


if __name__ == "__main__":
    main()