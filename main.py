import pygame, sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 24)
    dt = 0
    #  groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    #  containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)
    
    #  objects/entities
    active_player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()
    
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # Clear screen
        screen.fill("black")
        
        
        #GAME UPDATE
        updatable.update(dt)
        for entity_asteroid in asteroids:
            if active_player.collides_with(entity_asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if entity_asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    entity_asteroid.split()
                    shot.kill()
        
        
        #GAME RENDER
        for entity in drawable:
            entity.draw(screen)

        # Compute dt and fps
        dt = clock.tick(60)/1000.0
        fps = clock.get_fps()
        # Render fps & dt text
        fps_text = font.render(f"FPS: {fps:.1f}", True, (255, 255, 255))
        dt_text = font.render(f"dt: {dt:.4f}", True, (255, 255, 255))
        screen.blit(fps_text, (10, 10))
        screen.blit(dt_text, (10, 30))
        # Update display
        pygame.display.flip()
        #print(f"Inputlag: {dt}")
        
        
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
