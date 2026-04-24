import pygame
import sys
import random 
import os

pygame.init()

# Screen
WIDTH = 600 
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game - High Score")  

clock = pygame.time.Clock()

# Load images
player_img = pygame.image.load("player_car.png") 
enemy_img = pygame.image.load("enemy_car.png")
glass_img = pygame.image.load("glass_break.png")

player_img = pygame.transform.scale(player_img, (40, 80)) 
enemy_img = pygame.transform.scale(enemy_img, (40, 80))
glass_img = pygame.transform.scale(glass_img, (WIDTH, HEIGHT))

# Road
road_width = 300
road_x = (WIDTH - road_width) // 2  

# Road animation
line_width = 10
line_height = 40
line_gap = 30
road_lines = [y for y in range(0, HEIGHT, line_height + line_gap)]

# Player
car_x = WIDTH // 2 - 20
car_y = HEIGHT - 90
car_speed = 5

# Enemy settings
ENEMY_COUNT = 3
BASE_ENEMY_SPEED = 4
enemy_speed = BASE_ENEMY_SPEED
enemies = []

for _ in range(ENEMY_COUNT):
    enemies.append([
        random.randint(road_x, road_x + road_width - 40),
        random.randint(-600, -100)
    ])

# Fonts
font = pygame.font.SysFont(None, 30)
big_font = pygame.font.SysFont(None, 48)

# Restart Button
button_width = 160
button_height = 50
button_x = WIDTH // 2 - button_width // 2 
button_y = HEIGHT // 2 + 30

# High score file
HIGHSCORE_FILE = "highscore.txt"

if not os.path.exists(HIGHSCORE_FILE):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write("0")

with open(HIGHSCORE_FILE, "r") as f:
    high_score = int(f.read())

# Game variables
score = 0
game_over = False
glass_animation = False
running = True

def save_high_score(score):
    global high_score
    if score > high_score:
        high_score = score
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(high_score))

def reset_game():
    global car_x, score, game_over, enemy_speed, glass_animation

    car_x = WIDTH // 2 - 20
    score = 0
    enemy_speed = BASE_ENEMY_SPEED  
    game_over = False
    glass_animation = False

    enemies.clear()
    for _ in range(ENEMY_COUNT):
        enemies.append([
            random.randint(road_x, road_x + road_width - 40),
            random.randint(-600, -100)
        ])

while running:  
    clock.tick(60)   

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            save_high_score(score)
            running = False 

        if event.type == pygame.MOUSEBUTTONDOWN and game_over:
            mouse_pos = pygame.mouse.get_pos()
            if pygame.Rect(button_x, button_y, button_width, button_height).collidepoint(mouse_pos):
                reset_game()

    if not game_over:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and car_x > road_x:
            car_x -= car_speed

        if keys[pygame.K_RIGHT] and car_x < road_x + road_width - 40:
            car_x += car_speed

        player_rect = pygame.Rect(car_x, car_y, 40, 80)

        for enemy in enemies:

            enemy[1] += enemy_speed

            if enemy[1] > HEIGHT:
                enemy[1] = random.randint(-300, -100)
                enemy[0] = random.randint(road_x, road_x + road_width - 40)
                score += 1

                if score % 5 == 0:
                    enemy_speed += 1

            enemy_rect = pygame.Rect(enemy[0], enemy[1], 40, 80)

            if player_rect.colliderect(enemy_rect):
                game_over = True
                glass_animation = True
                save_high_score(score)

        for i in range(len(road_lines)):
            road_lines[i] += enemy_speed
            if road_lines[i] > HEIGHT:
                road_lines[i] = -line_height 

    # Background
    screen.fill((0, 160, 0))

    # Road
    pygame.draw.rect(screen, (60, 60, 60), (road_x, 0, road_width, HEIGHT))

    # Road lines
    center_x = road_x + road_width // 2 - line_width // 2
    for y in road_lines:
        pygame.draw.rect(screen, (255, 255, 255), (center_x, y, line_width, line_height)) 

    # Cars
    screen.blit(player_img, (car_x, car_y))
    for enemy in enemies:
        screen.blit(enemy_img, (enemy[0], enemy[1]))

    # Score
    screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))
    screen.blit(font.render(f"High Score: {high_score}", True, (255, 255, 255)), (10, 35))
    screen.blit(font.render(f"Speed: {enemy_speed}", True, (255, 255, 255)), (10, 60))

    # Glass break effect
    if glass_animation:
        screen.blit(glass_img, (0, 0))

    if game_over:
        screen.blit(big_font.render("GAME OVER", True, (255, 255, 255)),
                    (WIDTH // 2 - 120, HEIGHT // 2 - 60))

        pygame.draw.rect(screen, (0, 200, 0), (button_x, button_y, button_width, button_height))
        screen.blit(font.render("RESTART", True, (0, 0, 0)), 
                    (button_x + 30, button_y + 10))

    pygame.display.update()

pygame.quit()
sys.exit()