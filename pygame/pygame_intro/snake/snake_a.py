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

pygame.init()

# Screen setup
CELL = 20 #size of cell (snake, food)
COLS = 25
ROWS = 20

SCREEN_WIDTH = COLS * CELL
SCREEN_HEIGHT = COLS * ROWS

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game!")

clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (200, 0, 0)
WHITE = (255, 255, 255)

# Snake
snake = [[10, 3], [9, 3], [8, 3]]  # head  # tail

# To move right:
# new_head = old_head + direction
# new_head = [10, 3] + [1, 0]
# ne_head = [10 + 1, 3 + 0] = [11, 3]

direction = [1, 0]  # right


# Function to create food in a random position
def create_food():
    # select a random grid cell that the snake is not on and create a new food there
    while True:
        # random food position
        column = random.randint(0, COLS - 1)
        row = random.randint(0, ROWS - 1)
        food = [column, row]

        if food not in snake:
            return food


# Create first food
food = create_food()

# Game loop

running = True

while running:

    clock.tick(4)

    # Checking for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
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
    if (new_head[0] < 0 
        or new_head[0] >= COLS 
        or new_head[1] < 0 
        or new_head[1] >= ROWS):
        running = False

    # Check if the new head will hit the body of the snake
    if new_head in snake:
        running = False

    # insert the new_head
    snake.insert(0, new_head)


    # Check if snake eats food. If not, remove tail
    if snake[0] == food:
        # redraw food in new position
        food = create_food()
    else:
        snake.pop()

            #Draw screen!
    screen.fill(BLACK)

    # Draw food
    food_x = food[0] * CELL
    food_y = food[1] * CELL
    pygame.draw.rect(screen, RED, (food_x, food_y, CELL - 2, CELL - 2), border_radius=3)

    # Draw the snake:
    
    for i, (col, row) in enumerate(snake):
        x = col * CELL
        y = row * CELL
        color = None

        if i == 0:
            color = GREEN
        else:
            color = DARK_GREEN

        pygame.draw.rect(screen, GREEN, (x, y, CELL - 2, CELL - 2), border_radius=3)

    # Draw everything to the screen
    pygame.display.flip()

pygame.quit()