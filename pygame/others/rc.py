import pygame
import random

# Initialize Pygame
pygame.init()

# Screen
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racing Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
BLUE = (0, 0, 200)
GRAY = (50, 50, 50)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Player car
player_width, player_height = 50, 80
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - player_height - 10
player_speed = 5

# Obstacles
obstacle_width, obstacle_height = 50, 80
obstacles = []
obstacle_speed = 5
spawn_timer = 0

# Score
score = 0
font = pygame.font.SysFont(None, 36)

# Game loop
running = True
while running:
    screen.fill(GRAY)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key handling
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_width:
        player_x += player_speed

    # Spawn obstacles
    spawn_timer += 1
    if spawn_timer > 60:  # spawn every 1 second
        obs_x = random.randint(0, WIDTH - obstacle_width)
        obstacles.append([obs_x, -obstacle_height])
        spawn_timer = 0

    # Move obstacles
    remove_obstacles = []
    for obs in obstacles:
        obs[1] += obstacle_speed
        pygame.draw.rect(screen, RED, (obs[0], obs[1], obstacle_width, obstacle_height))

        # Collision detection
        player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
        obs_rect = pygame.Rect(obs[0], obs[1], obstacle_width, obstacle_height)
        if player_rect.colliderect(obs_rect):
            running = False  # Game over

        # Remove off-screen obstacles and increase score
        if obs[1] > HEIGHT:
            remove_obstacles.append(obs)
            score += 1

    for obs in remove_obstacles:
        obstacles.remove(obs)

    # Draw player car
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_width, player_height))

    # Draw score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    # Update display
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
