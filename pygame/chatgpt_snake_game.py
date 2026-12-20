# Full Snake Game in Python using pygame
# Install pygame first:
# pip install pygame
# 5/10
import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 600
GRID_SIZE = 20

# Colors
BLACK = (20, 20, 20)
GREEN = (52, 168, 83)
LIGHT_GREEN = (129, 201, 149)
RED = (234, 67, 53)
WHITE = (255, 255, 255)
GRAY = (40, 40, 40)

# Create screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Google Style Snake Game")

clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("Arial", 28)
big_font = pygame.font.SysFont("Arial", 48)

# Snake settings
snake = [(100, 100)]
snake_dir = (GRID_SIZE, 0)

# Food
food = (
    random.randrange(0, WIDTH, GRID_SIZE),
    random.randrange(0, HEIGHT, GRID_SIZE)
)

score = 0
speed = 1

# Draw grid
def draw_grid():
    for x in range(0, WIDTH, GRID_SIZE):
        pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y))

# Draw snake
def draw_snake():
    for i, segment in enumerate(snake):
        color = GREEN if i == 0 else LIGHT_GREEN
        pygame.draw.rect(
            screen,
            color,
            (segment[0], segment[1], GRID_SIZE, GRID_SIZE),
            border_radius=4
        )

# Draw food
def draw_food():
    pygame.draw.circle(
        screen,
        RED,
        (food[0] + GRID_SIZE // 2, food[1] + GRID_SIZE // 2),
        GRID_SIZE // 2
    )

# Show score
def show_score():
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

# Game Over screen
def game_over():
    over_text = big_font.render("GAME OVER", True, RED)
    restart_text = font.render("Press R to Restart or Q to Quit", True, WHITE)

    screen.blit(
        over_text,
        (WIDTH // 2 - over_text.get_width() // 2, HEIGHT // 2 - 60)
    )

    screen.blit(
        restart_text,
        (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 10)
    )

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    main()
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

# Main game function
def main():
    global snake, snake_dir, food, score, speed

    snake = [(100, 100)]
    snake_dir = (GRID_SIZE, 0)

    food = (
        random.randrange(0, WIDTH, GRID_SIZE),
        random.randrange(0, HEIGHT, GRID_SIZE)
    )

    score = 0
    speed = 10

    running = True

    while running:
        clock.tick(speed)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and snake_dir != (0, GRID_SIZE):
                    snake_dir = (0, -GRID_SIZE)

                elif event.key == pygame.K_DOWN and snake_dir != (0, -GRID_SIZE):
                    snake_dir = (0, GRID_SIZE)

                elif event.key == pygame.K_LEFT and snake_dir != (GRID_SIZE, 0):
                    snake_dir = (-GRID_SIZE, 0)

                elif event.key == pygame.K_RIGHT and snake_dir != (-GRID_SIZE, 0):
                    snake_dir = (GRID_SIZE, 0)

        # Move snake
        head_x = snake[0][0] + snake_dir[0]
        head_y = snake[0][1] + snake_dir[1]

        new_head = (head_x, head_y)

        # Collision with walls
        if (
            head_x < 0 or
            head_x >= WIDTH or
            head_y < 0 or
            head_y >= HEIGHT
        ):
            game_over()

        # Collision with self
        if new_head in snake:
            game_over()

        snake.insert(0, new_head)

        # Eat food
        if new_head == food:
            score += 1

            while food in snake:
                food = (
                    random.randrange(0, WIDTH, GRID_SIZE),
                    random.randrange(0, HEIGHT, GRID_SIZE)
                )
        else:
            snake.pop()

        # Drawing
        screen.fill(BLACK)

        draw_grid()
        draw_snake()
        draw_food()
        show_score()

        pygame.display.update()

# Start game
main()