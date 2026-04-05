import pygame
import sys
from logger import log_event
from constants import *
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot



def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable    
    Shot.containers = (shots, updatable, drawable)
    asteroid_field = AsteroidField()
    
    dt = 0

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        for obj in updatable:
            obj.update(dt)

        for asteroid in asteroids:                  # Player vs Asteroid collision
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()

        for asteroid in asteroids.copy():           # Shot vs Asteroid collision           
            for shot in shots.copy():               # Use .copy() to avoid modifying while iterating
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split ()
                    shot.kill()

        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()

        # limit the frqame rate to 60 FPS
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
