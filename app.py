import pygame
import sys

pygame.init()

# window size
WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My First Car Game Window")

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 150, 0))   # green background
    pygame.display.update()

pygame.quit()
sys.exit()
