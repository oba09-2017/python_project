import pygame
import sys
import random
import math

pygame.init()

# Screen
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Minecraft 2D Advanced")

clock = pygame.time.Clock()

# World settings
TILE = 32
cols = WIDTH // TILE
rows = HEIGHT // TILE

# Colors
COLORS = {
    "grass": (34, 177, 76),
    "dirt": (185, 122, 87),
    "stone": (120, 120, 120),
    "sky_day": (135, 206, 235),
    "sky_night": (10, 10, 40),
}

# Player
player = pygame.Rect(200, 200, 28, 28)
vel_y = 0
gravity = 0.5
on_ground = False

# Camera
camera_x = 0

# Inventory
inventory = {
    "grass": 10,
    "dirt": 10,
    "stone": 10
}
selected_block = "grass"

# World storage
world = {}

def generate_column(x):
    height = int(8 + 3 * math.sin(x * 0.3))
    for y in range(height, 20):
        if y == height:
            world[(x, y)] = "grass"
        elif y < height + 3:
            world[(x, y)] = "dirt"
        else:
            world[(x, y)] = "stone"

# Generate initial world
for x in range(-50, 50):
    generate_column(x)

# Day/night cycle
time = 0

def get_sky_color():
    t = (math.sin(time * 0.01) + 1) / 2
    return (
        int(COLORS["sky_night"][0] * (1 - t) + COLORS["sky_day"][0] * t),
        int(COLORS["sky_night"][1] * (1 - t) + COLORS["sky_day"][1] * t),
        int(COLORS["sky_night"][2] * (1 - t) + COLORS["sky_day"][2] * t),
    )

# Main loop
while True:
    clock.tick(60)
    time += 1

    screen.fill(get_sky_color())

    keys = pygame.key.get_pressed()

    # Movement
    if keys[pygame.K_a]:
        player.x -= 4
    if keys[pygame.K_d]:
        player.x += 4

    # Gravity
    vel_y += gravity
    player.y += vel_y
    on_ground = False

    # Collision
    for (wx, wy), block in world.items():
        rect = pygame.Rect(wx*TILE - camera_x, wy*TILE, TILE, TILE)
        if player.colliderect(rect):
            if vel_y > 0:
                player.bottom = rect.top
                vel_y = 0
                on_ground = True

    if keys[pygame.K_SPACE] and on_ground:
        vel_y = -10

    # Camera follows player
    camera_x = player.x - WIDTH // 2

    # Generate terrain as you move
    player_tile_x = player.x // TILE
    for x in range(player_tile_x - 30, player_tile_x + 30):
        if (x, 0) not in world:
            generate_column(x)

    # Draw world
    for (wx, wy), block in world.items():
        rect = pygame.Rect(wx*TILE - camera_x, wy*TILE, TILE, TILE)
        if rect.right < 0 or rect.left > WIDTH:
            continue
        pygame.draw.rect(screen, COLORS[block], rect)

    # Mouse actions
    mouse = pygame.mouse.get_pressed()
    mx, my = pygame.mouse.get_pos()

    grid_x = (mx + camera_x) // TILE
    grid_y = my // TILE

    if mouse[0]:  # break block
        if (grid_x, grid_y) in world:
            block_type = world.pop((grid_x, grid_y))
            inventory[block_type] += 1

    if mouse[2]:  # place block
        if inventory[selected_block] > 0:
            if (grid_x, grid_y) not in world:
                world[(grid_x, grid_y)] = selected_block
                inventory[selected_block] -= 1

    # Change selected block
    if keys[pygame.K_1]:
        selected_block = "grass"
    if keys[pygame.K_2]:
        selected_block = "dirt"
    if keys[pygame.K_3]:
        selected_block = "stone"

    # Draw player
    pygame.draw.rect(screen, (255, 50, 50), player)

    # Draw inventory
    font = pygame.font.SysFont(None, 24)
    y_offset = 10
    for item, count in inventory.items():
        text = font.render(f"{item}: {count}", True, (255,255,255))
        screen.blit(text, (10, y_offset))
        y_offset += 20

    text = font.render(f"Selected: {selected_block}", True, (255,255,0))
    screen.blit(text, (10, y_offset))

    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
