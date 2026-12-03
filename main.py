from gradient import update_top_bar
import logger
import pygame # type: ignore
from pygame.display import update # type: ignore
from asteroid import Asteroid
import constants
from logger import log_event, log_state
from shot import Shot
from player import Player
from asteroidfield import AsteroidField
import gradient
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(
        f"Screen width: {constants.SCREEN_WIDTH}\n" 
        f"Screen height: {constants.SCREEN_HEIGHT}"
    )
    screen_resize_width = constants.SCREEN_WIDTH
    screen_resize_height = constants.SCREEN_HEIGHT
    pygame.init()
    screen = pygame.display.set_mode(
        (screen_resize_width, screen_resize_height), 
        pygame.RESIZABLE
    )
    clock = pygame.time.Clock()
    dt = 0.0
    player_score = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable
    player = Player(
        screen_resize_width / 2,
        screen_resize_height / 2,
        screen_resize_width,
        screen_resize_height,
    )
    asteroid_field = AsteroidField(screen_resize_width, screen_resize_height)
    top_rect, gradient_surf = update_top_bar(*screen.get_size())
    gradient_surf.set_alpha(128)        
    while True:
        logger.log_state()
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                print("Game Over! - Final Score:", player_score)
                return
            if keys[pygame.K_ESCAPE]:
                print("Game Over! - Final Score:", player_score)
                pygame.quit()
                exit()
            elif event.type == pygame.VIDEORESIZE:  # Check if the user dragged the window borders or maximized/restored the window
                # Recalculate the Rect and re-render the gradient Surface using the new width (event.w) and height (event.h) supplied by the event
                screen_resize_width, screen_resize_height = event.w, event.h
                # Keep entity bounds synchronized without changing startup defaults in constants.py.
                player.resize(screen_resize_width, screen_resize_height)
                for asteroid in asteroids:
                    asteroid.resize(screen_resize_width, screen_resize_height)
                asteroid_field.resize(screen_resize_width, screen_resize_height)
                screen = pygame.display.set_mode(
                    (screen_resize_width, screen_resize_height), 
                    pygame.RESIZABLE
                )
                top_rect, gradient_surf = update_top_bar(event.w, event.h)
                gradient_surf.set_alpha(128)
        screen.fill("black")
        updatable.update(dt)
        for object in asteroids:
            if object.collides_with(player):
                logger.log_event("player_hit")
                print("Game Over! - Final Score:", player_score)
                sys.exit()
        for object in asteroids:
            for shot in shots:
                if object.collides_with(shot):
                    logger.log_event("asteroid_shot")
                    object.split()
                    shot.kill()
                    player_score += 1
        for object in drawable:
            object.draw(screen) 
        screen.blit(gradient_surf, top_rect)
        pygame.display.flip()
        dt = clock.tick(60) / 1000
    

if __name__ == "__main__":
    main()
