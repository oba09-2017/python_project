import pygame
import time
import random

# Initialize Pygame
pygame.init()

# --- Configuration & Colors ---
white = (255, 255, 255)
yellow = (255, 255, 102)
black = (0, 0, 0)
red = (213, 50, 80)
green = (0, 255, 0)
dark_green = (0, 155, 0)
bg_color = (40, 40, 40) # Dark gray background

# Display dimensions
dis_width = 800
dis_height = 600

# Set up the display
dis = pygame.display.set_mode((dis_width, dis_height))
pygame.display.set_caption('Google-Style Snake Game')

# Game clock and speed
clock = pygame.time.Clock()
snake_block = 20
snake_speed = 15

# Fonts
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

def display_score(score):
    """Renders the current score on the screen."""
    value = score_font.render("Score: " + str(score), True, yellow)
    dis.blit(value, [10, 10])

def draw_snake(snake_block, snake_list):
    """Draws the snake on the screen."""
    for i, x in enumerate(snake_list):
        # Make the head a slightly different color for clarity
        if i == len(snake_list) - 1:
            pygame.draw.rect(dis, green, [x[0], x[1], snake_block, snake_block])
        else:
            pygame.draw.rect(dis, dark_green, [x[0], x[1], snake_block, snake_block])

def message(msg, color):
    """Displays a message in the center of the screen."""
    mesg = font_style.render(msg, True, color)
    dis.blit(mesg, [dis_width / 6, dis_height / 3])

def gameLoop():
    """Main game loop."""
    game_over = False
    game_close = False

    # Initial Snake position (center)
    x1 = dis_width / 2
    y1 = dis_height / 2

    # Movement variables
    x1_change = 0
    y1_change = 0

    snake_List = []
    Length_of_snake = 1

    # Generate initial food position
    foodx = round(random.randrange(0, dis_width - snake_block) / 20.0) * 20.0
    foody = round(random.randrange(0, dis_height - snake_block) / 20.0) * 20.0

    while not game_over:

        # --- Game Over Screen ---
        while game_close == True:
            dis.fill(bg_color)
            message("You Lost! Press C to Play Again or Q to Quit", red)
            display_score(Length_of_snake - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        # --- Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                # Prevent the snake from reversing into itself
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change = -snake_block
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change = snake_block
                    y1_change = 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change = -snake_block
                    x1_change = 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change = snake_block
                    x1_change = 0

        # --- Wall Collision Logic ---
        if x1 >= dis_width or x1 < 0 or y1 >= dis_height or y1 < 0:
            game_close = True

        # --- Movement Update ---
        x1 += x1_change
        y1 += y1_change
        dis.fill(bg_color)
        
        # Draw Food (Apple)
        pygame.draw.rect(dis, red, [foodx, foody, snake_block, snake_block])

        # --- Snake Growth & Self-Collision ---
        snake_Head = []
        snake_Head.append(x1)
        snake_Head.append(y1)
        snake_List.append(snake_Head)
        
        # Remove the tail segment if we haven't eaten food
        if len(snake_List) > Length_of_snake:
            del snake_List[0]

        # Check if the snake hit itself
        for x in snake_List[:-1]:
            if x == snake_Head:
                game_close = True

        draw_snake(snake_block, snake_List)
        display_score(Length_of_snake - 1)

        pygame.display.update()

        # --- Food Collision Logic ---
        if x1 == foodx and y1 == foody:
            # Generate new food
            foodx = round(random.randrange(0, dis_width - snake_block) / 20.0) * 20.0
            foody = round(random.randrange(0, dis_height - snake_block) / 20.0) * 20.0
            Length_of_snake += 1

        # Control the frame rate
        clock.tick(snake_speed)

    pygame.quit()
    quit()

# Start the game
if __name__ == "__main__":
    gameLoop()