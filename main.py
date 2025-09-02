import pygame
from constants import *
from player import *
from astroid import *
from asteroidfield import *

def main():
    print("Starting Asteroids!")
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)
    #Createing a starting point
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    #Setting the screen display
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    #creating the
    x = SCREEN_WIDTH/2
    y = SCREEN_HEIGHT/2
    #Creating the groups for the game
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    astroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    #Creating the contaniners for the game
    Player.containers = (updatable, drawable)
    Astroid.containers = (astroids,updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots,updatable,drawable)
    #creating the player
    player = Player(x,y)
    astroidField = AsteroidField()
    
    while True:
        screen.fill("black")
        updatable.update(dt)
        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()
        for astroid in astroids:
            if(astroid.collision(player) == True):
                return print("Game Over!")
            for shot in shots:
                if(astroid.collision(shot) == True):
                    astroid.split()
                    shot.kill()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        #Timer for fps
        dt = clock.tick(60)/1000



if __name__ == "__main__":
    main()


