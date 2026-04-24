import pygame
import sys
import random

pygame.init()

# screen size
WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Game - Step 7 Enemy Car")

clock = pygame.time.Clock()

# road settings
road_width = 300
road_x = (WIDTH - road_width) // 2

# player car
car_width = 40
car_height = 80
car_x = WIDTH // 2 - car_width // 2
car_y = HEIGHT - car_height - 10
car_speed = 5

# enemy car
enemy_width = 40
enemy_height = 80
enemy_x = random.randint(road_x, road_x + road_width - enemy_width)
enemy_y = -100
enemy_speed = 5

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and car_x > road_x:
        car_x -= car_speed
    if keys[pygame.K_RIGHT] and car_x < road_x + road_width - car_width:
        car_x += car_speed

    # enemy movement
    enemy_y += enemy_speed
    if enemy_y > HEIGHT:
        enemy_y = -100
        enemy_x = random.randint(road_x, road_x + road_width - enemy_width)

    # background
    screen.fill((0, 180, 0))

    # road
    pygame.draw.rect(screen, (60, 60, 60),
                     (road_x, 0, road_width, HEIGHT))

    # player car (red)
    pygame.draw.rect(screen, (255, 0, 0),
                     (car_x, car_y, car_width, car_height))

    # enemy car (blue)
    pygame.draw.rect(screen, (0, 0, 255),
                     (enemy_x, enemy_y, enemy_width, enemy_height))

    pygame.display.update()

pygame.quit()
sys.exit()
