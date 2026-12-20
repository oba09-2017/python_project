import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Clone")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 200, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Bird properties
bird_x = 50
bird_y = HEIGHT // 2
bird_radius = 15
bird_vel = 0
gravity = 0.5
jump_strength = -10

# Pipe properties
pipe_width = 70
pipe_gap = 150
pipe_speed = 4
pipes = []

# Score
score = 0
font = pygame.font.SysFont(None, 36)

# Add a new pipe
def add_pipe():
    y = random.randint(100, HEIGHT - 100 - pipe_gap)
    pipes.append([WIDTH, y, False])  # x, y, scored=False

add_pipe()

# Game loop
running = True
while running:
    screen.fill(WHITE)

    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN or event.type == pygame.MOUSEBUTTONDOWN:
            bird_vel = jump_strength

    # Bird physics
    bird_vel += gravity
    bird_y += bird_vel

    # Draw bird
    pygame.draw.circle(screen, BLUE, (int(bird_x), int(bird_y)), bird_radius)

    # Move and draw pipes
    remove_pipes = []
    for pipe in pipes:
        pipe[0] -= pipe_speed  # Move pipe left

        # Top and bottom rectangles
        top_rect = pygame.Rect(pipe[0], 0, pipe_width, pipe[1])
        bottom_rect = pygame.Rect(pipe[0], pipe[1] + pipe_gap, pipe_width, HEIGHT - pipe[1] - pipe_gap)

        pygame.draw.rect(screen, GREEN, top_rect)
        pygame.draw.rect(screen, GREEN, bottom_rect)

        # Collision detection
        bird_rect = pygame.Rect(bird_x - bird_radius, bird_y - bird_radius, bird_radius*2, bird_radius*2)
        if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
            running = False

        # Scoring
        if not pipe[2] and pipe[0] + pipe_width < bird_x:
            score += 1
            pipe[2] = True

        # Remove off-screen pipes
        if pipe[0] + pipe_width < 0:
            remove_pipes.append(pipe)

    for pipe in remove_pipes:
        pipes.remove(pipe)

    # Add new pipes
    if len(pipes) == 0 or pipes[-1][0] < WIDTH - 200:
        add_pipe()

    # Draw score
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    # Check for hitting floor or ceiling
    if bird_y - bird_radius < 0 or bird_y + bird_radius > HEIGHT:
        running = False

    # Update display
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
  