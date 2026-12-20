"""
Logic for movement:
- calculate new head
- Insert new head
- if head is in same position as food:
    eat food
    increases by one cell
- else:
    remove the tail




direction values:
right = [1, 0]
left = [-1, 0]
up = [0, -1]
down = [0, 1]
"""


import pygame
import random
import json


pygame.init()


# Screen setup
CELL = 20  # size of cell (snake, food)
COLS = 25
ROWS = 22
GAME_ROWS = 20


SCREEN_WIDTH = COLS * CELL
SCREEN_HEIGHT = ROWS * CELL
SCORE_BAR_HEIGHT = CELL * 2


screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game!")


clock = pygame.time.Clock()


# Font sizes:
font_big = pygame.font.SysFont("Arial", 36, bold=True)
font_medium = pygame.font.SysFont("Arial", 22, bold=True)
font_small = pygame.font.SysFont("Arial", 18)


# Colors
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (200, 0, 0)
WHITE = (255, 255, 255)
GRAY = (118, 118, 118, 50)


# Snake
snake = [[10, 3], [9, 3], [8, 3]]  # head  # tail


direction = [1, 0]  # right


score = 0


# Get current high score if it exists from json file.
with open("snake/best_score.json", "r") as best:
    best = json.load(best)


best_score = best["best_score"]






# Function to create food in a random position
def create_food():
    # select a random grid cell that the snake is not on and create a new food there
    while True:
        # random food position
        column = random.randint(0, COLS - 1)
        row = random.randint(0, GAME_ROWS - 1)
        food = [column, row]


        if food not in snake:
            return food




# Defining a function to draw the score bar
def draw_score_bar(surface, score):
    pygame.draw.rect(surface, BLACK, (0, 0, SCREEN_WIDTH, SCORE_BAR_HEIGHT))


    score_text = font_medium.render(f"Score: {score}", True, WHITE)
    surface.blit(score_text, (12, SCORE_BAR_HEIGHT // 2 - score_text.get_height() // 2))


    best_score_text = font_medium.render(f"Best: {best_score}", True, GREEN)
    surface.blit(
        best_score_text,
        (
            COLS * CELL - best_score_text.get_width() - 12,
            SCORE_BAR_HEIGHT // 2 - score_text.get_height() // 2,
        ),
    )


def draw_game_over(surface, score, best_score):
    # Drawing the game over screen
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 120))
    surface.blit(overlay, (0, 0))


    # Create the game over text
    center_x = SCREEN_WIDTH / 2
    game_over_text = font_big.render("GAME OVER!", True, RED)
    x_position = center_x - game_over_text.get_width()
    surface.blit(game_over_text, (x_position // 2, 120))


    # Create the score text to display on Game Over
    score_text = font_medium.render(f"Score: {score}", True, WHITE)
    score_x_position = center_x - score_text.get_width()
    surface.blit(score_text, (score_x_position // 2, 200))


    # Create the best score text
    # Check if score is a new best score
    is_new_best_score = score > 0 and score > best_score
    best_score_color = GREEN if is_new_best_score else GRAY
    best_label = "NEW BEST!" if is_new_best_score else f"Best: {best_score}"


    best_text = font_medium.render(best_label, True, best_score_color)
    surface.blit(best_text, (center_x - best_text.get_width() // 2, 235))






def update_high_score(best):
    if score > best_score:
        best["best_score"] = score
        with open("snake/best_score.json", "w") as new_best:
            json.dump(best, new_best)




# Create first food
food = create_food()




# Game loop
running = True


while running:


    clock.tick(4)


    # Checking for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print("Ending game. Reason: event.type == pygame.QUIT")
            update_high_score(best)
            running = False


        # Check if event is a key press
        if event.type == pygame.KEYDOWN:
            # include extra condition...
            if event.key == pygame.K_UP and direction != [0, 1]:
                direction = [0, -1]
            if event.key == pygame.K_DOWN and direction != [0, -1]:
                direction = [0, 1]
            if event.key == pygame.K_LEFT and direction != [1, 0]:
                direction = [-1, 0]
            if event.key == pygame.K_RIGHT and direction != [-1, 0]:
                direction = [1, 0]


    # Move the snake
    # Calculate new head
    old_head = snake[0]
    new_head = [old_head[0] + direction[0], old_head[1] + direction[1]]


    # Check if the new head will hit a wall
    if new_head[0] < 0 or new_head[0] >= COLS or new_head[1] < 0 or new_head[1] >= ROWS:
        update_high_score(best)
        draw_game_over(screen, score, best_score)
        pygame.display.flip()
        continue


    # Check if the new head will hit the body of the snake
    if new_head in snake:
        update_high_score(best)
        draw_game_over(screen, score, best_score)
        pygame.display.flip()
        continue


    # insert the new_head
    snake.insert(0, new_head)


    # Check if snake eats food. If not, remove tail
    if snake[0] == food:
        # Increment the score
        score += 1
        # redraw food in new position
        food = create_food()
    else:
        snake.pop()


    # Draw screen!
    # screen.fill(BLACK)
    pygame.draw.rect(
        screen,
        BLACK,
        (0, SCORE_BAR_HEIGHT, SCREEN_WIDTH, SCREEN_HEIGHT - SCORE_BAR_HEIGHT),
    )


    # Draw food
    food_x = food[0] * CELL
    food_y = food[1] * CELL
    pygame.draw.rect(screen, RED, (food_x, food_y, CELL, CELL))


    # Draw the snake:
    for i, (col, row) in enumerate(snake):
        x = col * CELL
        y = row * CELL
        color = None


        if i == 0:
            color = GREEN
        else:
            color = DARK_GREEN


        pygame.draw.rect(screen, color, (x, y, CELL - 2, CELL - 2), border_radius=3)


    # Draw everything to the screen
    draw_score_bar(screen, score)
    pygame.display.flip()


print("Ending game. Reason: pygame.quit() event")
pygame.quit()