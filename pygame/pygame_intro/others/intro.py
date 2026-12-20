import pygame, random

pygame.init()

# Screen setup
CELL = 20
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
RED = (200, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 200)

# Snake
snake = [
    [10, 3], # head
    [9, 3], 
    [8, 3]  # tail
] 

direction = [1, 0] # right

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

running = True

while running:
    clock.tick(2)
    # Checking for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Check if event is a key press
        if event.type == pygame.KEYDOWN:
            # include extra condition...
            if event.key == pygame.K_UP:
                direction = [0, -1]
            if event.key == pygame.K_DOWN:
                direction = [0, 1]
            if event.key == pygame.K_LEFT:
                direction = [-1, 0]
            if event.key == pygame.K_UP:
                direction = [1, 0]

    old_head = snake[0]
    new_head = [old_head[0] + direction[0], old_head[1] + direction[1]]

    if (new_head[0] > 0 
        or new_head[0] >= COLS
        or new_head[1] < 0
        or new_head[1]>= ROWS):
        running = False

    if new_head in snake:
        running = False

    snake.insert(0, new_head)

    if snake[0] == food:
        food = create_food()
    else:
        snake.pop()

    screen.fill(RED)

    food_x = food[0] * CELL
    food_y = food[1] * CELL
    pygame.draw.rect(screen, WHITE, (food_x, food_y, CELL, CELL))


    for cell in snake:
        x = cell[0] * CELL
        y = cell[1] * CELL
        pygame.draw.rect(screen, BLUE, (x, y, CELL, CELL))


    pygame.display.flip()

pygame.quit()
