import pygame
import sys

pygame.init()

# screen size
WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Game - Step 4 Road")

clock = pygame.time.Clock()

# road settings
road_width = 300
road_x = (WIDTH - road_width) // 2

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # background (grass)
    screen.fill((0, 180, 0))

    # road
    pygame.draw.rect(screen, (60, 60, 60),
                     (road_x, 0, road_width, HEIGHT))

    pygame.display.update()

pygame.quit()
sys.exit()
