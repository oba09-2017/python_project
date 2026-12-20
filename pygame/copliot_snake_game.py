import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Game constants
WIDTH, HEIGHT = 600, 400
BLOCK_SIZE = 20
FPS = 10

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
DARK_GRAY = (40, 40, 40)
YELLOW = (255, 255, 0)

# Set up display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game (Python)")

clock = pygame.time.Clock()
font_small = pygame.font.SysFont("consolas", 20)
font_large = pygame.font.SysFont("consolas", 40)


def draw_text(text, font, color, surface, x, y, center=True):
    render = font.render(text, True, color)
    rect = render.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    surface.blit(render, rect)


def random_food_position():
    x = random.randint(0, (WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
    y = random.randint(0, (HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
    return x, y


def main_game():
    # Initial snake setup
    snake_pos = [WIDTH // 2, HEIGHT // 2]
    snake_body = [
        [snake_pos[0], snake_pos[1]],
        [snake_pos[0] - BLOCK_SIZE, snake_pos[1]],
        [snake_pos[0] - 2 * BLOCK_SIZE, snake_pos[1]],
    ]
    direction = "RIGHT"
    change_to = direction

    # Food
    food_pos = list(random_food_position())
    food_spawn = True

    score = 0
    game_over = False

    while True:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Key events
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    change_to = "UP"
                elif event.key == pygame.K_DOWN:
                    change_to = "DOWN"
                elif event.key == pygame.K_LEFT:
                    change_to = "LEFT"
                elif event.key == pygame.K_RIGHT:
                    change_to = "RIGHT"
                elif event.key == pygame.K_r and game_over:
                    # Restart game
                    return True
                elif event.key == pygame.K_q and game_over:
                    pygame.quit()
                    sys.exit()

        # If game over, show screen and wait for R/Q
        if game_over:
            screen.fill(BLACK)
            draw_text("GAME OVER", font_large, RED, screen, WIDTH // 2, HEIGHT // 2 - 40)
            draw_text(f"Score: {score}", font_small, WHITE, screen, WIDTH // 2, HEIGHT // 2 + 5)
            draw_text("Press R to Restart or Q to Quit", font_small, YELLOW, screen, WIDTH // 2, HEIGHT // 2 + 40)
            pygame.display.flip()
            clock.tick(FPS)
            continue

        # Validate direction (no reverse)
        if change_to == "UP" and direction != "DOWN":
            direction = "UP"
        if change_to == "DOWN" and direction != "UP":
            direction = "DOWN"
        if change_to == "LEFT" and direction != "RIGHT":
            direction = "LEFT"
        if change_to == "RIGHT" and direction != "LEFT":
            direction = "RIGHT"

        # Move snake
        if direction == "UP":
            snake_pos[1] -= BLOCK_SIZE
        elif direction == "DOWN":
            snake_pos[1] += BLOCK_SIZE
        elif direction == "LEFT":
            snake_pos[0] -= BLOCK_SIZE
        elif direction == "RIGHT":
            snake_pos[0] += BLOCK_SIZE

        # Snake body growing mechanism
        snake_body.insert(0, list(snake_pos))

        # Check if snake ate food
        if snake_pos[0] == food_pos[0] and snake_pos[1] == food_pos[1]:
            score += 1
            food_spawn = False
        else:
            snake_body.pop()

        # Spawn new food
        if not food_spawn:
            food_pos = list(random_food_position())
        food_spawn = True

        # Check collisions with walls
        if (
            snake_pos[0] < 0
            or snake_pos[0] >= WIDTH
            or snake_pos[1] < 0
            or snake_pos[1] >= HEIGHT
        ):
            game_over = True

        # Check collisions with self
        for block in snake_body[1:]:
            if snake_pos[0] == block[0] and snake_pos[1] == block[1]:
                game_over = True
                break

        # Draw everything
        screen.fill(DARK_GRAY)

        # Draw snake
        for segment in snake_body:
            pygame.draw.rect(
                screen,
                GREEN,
                pygame.Rect(segment[0], segment[1], BLOCK_SIZE, BLOCK_SIZE),
            )

        # Draw food
        pygame.draw.rect(
            screen,
            RED,
            pygame.Rect(food_pos[0], food_pos[1], BLOCK_SIZE, BLOCK_SIZE),
        )

        # Draw score
        draw_text(f"Score: {score}", font_small, WHITE, screen, 10, 10, center=False)

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    # Simple loop to allow restarting without closing window
    while True:
        restarted = main_game()
        if not restarted:
            break
# chatgpt 5/10
# copliot 4/10
# use.ai 0/10
# gemimi 10/10