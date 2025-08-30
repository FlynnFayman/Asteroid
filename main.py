import pygame
from constants import *
from player import *

def main():
    print("Starting Asteroids!")
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)
    pygame.init()
    Clock = pygame.time.Clock()
    dt = 0
    #Setting the screen display
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    x = SCREEN_WIDTH/2
    y = SCREEN_HEIGHT/2
    player = Player(x,y)

    while True:
        screen.fill("black")
        player.draw(screen)
        pygame.display.flip()
        player.update(dt)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        #Timer for fps
        dt = Clock.tick(60)/1000



if __name__ == "__main__":
    main()


