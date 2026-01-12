import pygame, sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from logger import log_event
from circleshape import CircleShape
from shot import Shot


def main():
    clock = pygame.time.Clock()
    dt = 0

    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    #print(f"Screen width: {SCREEN_WIDTH}")
    #print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    #player def
    character = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    field = AsteroidField()


    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        
        dt = clock.tick(60)/1000
        # print (dt)
        # print(len(shots))        
        updatable.update(dt)
        
        for rock in asteroids:
            if rock.collides_with (character) == 1:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for bullet in shots:
                if bullet.collides_with (rock) == 1:
                    log_event("asteroid_shot")
                    rock.split()
                    bullet.kill()


        for object in drawable:
            object.draw(screen)    
        pygame.display.flip()
        

        
if __name__ == "__main__":
    main()
