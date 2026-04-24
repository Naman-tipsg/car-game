import pygame
import sys

pygame.init()

# screen size
WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Game - Step 6 Movement")

clock = pygame.time.Clock()

# road settings
road_width = 300
road_x = (WIDTH - road_width) // 2

# player car settings
car_width = 40
car_height = 80
car_x = WIDTH // 2 - car_width // 2
car_y = HEIGHT - car_height - 10
car_speed = 5

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and car_x > road_x:
        car_x -= car_speed

    if keys[pygame.K_RIGHT] and car_x < road_x + road_width - car_width:
        car_x += car_speed

    # background
    screen.fill((0, 180, 0))

    # road
    pygame.draw.rect(screen, (60, 60, 60),
                     (road_x, 0, road_width, HEIGHT))

    # player car
    pygame.draw.rect(screen, (255, 0, 0),
                     (car_x, car_y, car_width, car_height))

    pygame.display.update()

pygame.quit()
sys.exit()
