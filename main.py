import sys
import pygame
import constants
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from shot import Shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0  # Delta time: seconds elapsed since last frame

    # Groups that track all game objects
    updatable = pygame.sprite.Group()  # Objects that have an update() method
    drawable = pygame.sprite.Group()   # Objects that have a draw() method
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Register groups so Player auto-joins them on creation
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    # Spawn the player in the center of the screen
    player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    
    
    # Main game loop
    while True:
        log_state()

        # Clear the screen each frame
        screen.fill("black")

        # Update all game objects (physics, movement, etc.)
        updatable.update(dt)
        
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
            
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        # Draw all game objects to the screen
        for obj in drawable:
            obj.draw(screen)

        # Push the frame to the display
        pygame.display.flip()

        # Cap at 60 FPS and get time since last frame in seconds
        dt = clock.tick(60) / 1000

        # Handle window/input events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return


if __name__ == "__main__":
    main()
