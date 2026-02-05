import pygame
from constants import *
from logger import log_state

def main():
    print("Running...")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    loop(screen, clock, dt)






def loop(screen, clock, dt):
    # main loop
    while True:
        log_state()

        # even loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill('black')
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        print(dt)







if __name__ == "__main__":
    main()
