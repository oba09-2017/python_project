import pygame
import random

pygame.init()
CELL = 20
COLS = 25
ROWS = 20


SCREEN_WIDTH,SCREEN_HEIGHT = 500, 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("SNAKE GAME.PY  ")

clock = pygame.time.Clock()



running = True

RED = (200, 0, 0)
BLUE = (0, 0, 200)
GREEN = (0, 200, 0)
YELLOW = (200, 200, 0)  
# MAGENTA = (255, 0, 255) 
# CYAN = (0, 255, 255)    

snake = [10, 3], [9, 3], [8, 3], [7, 3], [6, 3]

direction = [1, 0]

x = 190
y = 170

width = 60
height = 60

min_x = 0
min_y = 0
max_x = SCREEN_WIDTH - width
max_y = SCREEN_HEIGHT - height


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False



    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x -= 0.5
    if keys[pygame.K_RIGHT]:
        x += 0.5
    if  keys[pygame.K_UP]:
        y -= 0.5
    if  keys[pygame.K_DOWN]:
        y += 0.5

    if x < min_x:
        x = min_x
    if x > max_x:
        x = max_x

    if y < min_y:
        y = min_y
    if y > max_y:
        y = max_y


    screen.fill(RED)
    pygame.draw.rect(screen, YELLOW, (x, y, width, height))


    pygame.display.flip()

pygame.quit()
