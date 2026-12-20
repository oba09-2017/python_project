import pygame
import sys

pygame.init()

# --- Screen ---
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Parkour Game - Full Version")

# --- Colors ---
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
GRAY = (100, 100, 100)

# --- Clock ---
clock = pygame.time.Clock()
FPS = 60

# --- Font ---
font = pygame.font.SysFont(None, 36)

# --- Player ---
player = pygame.Rect(100, 300, 50, 50)
player_vel_x = 5
player_vel_y = 0
gravity = 0.5
jump_strength = -12
wall_jump_x = 8
wall_jump_y = -12

on_ground = False
touch_left = False
touch_right = False

# --- Camera ---
camera_x = 0

# --- Levels ---
levels = [
    {
        "platforms": [
            pygame.Rect(0, 550, 2000, 50),
            pygame.Rect(300, 450, 200, 20),
            pygame.Rect(600, 350, 200, 20),
            pygame.Rect(900, 250, 200, 20),
        ],
        "moving": [
            {"rect": pygame.Rect(1200, 400, 150, 20), "dir": 1}
        ],
        "lava": [
            pygame.Rect(500, 570, 300, 30)
        ],
        "end_x": 1800
    },

    {
        "platforms": [
            pygame.Rect(0, 550, 2500, 50),
            pygame.Rect(400, 480, 150, 20),
            pygame.Rect(700, 380, 150, 20),
            pygame.Rect(1000, 280, 150, 20),
            pygame.Rect(1300, 180, 150, 20),
        ],
        "moving": [
            {"rect": pygame.Rect(1600, 350, 120, 20), "dir": -1}
        ],
        "lava": [
            pygame.Rect(800, 570, 400, 30)
        ],
        "end_x": 2200
    }
]

current_level = 0

def load_level(index):
    global platforms, moving_platforms, lava, player_vel_y, camera_x
    data = levels[index]
    platforms = data["platforms"]
    moving_platforms = data["moving"]
    lava = data["lava"]
    player.x, player.y = 100, 300
    player_vel_y = 0
    camera_x = 0

load_level(current_level)

# --- Game Loop ---
running = True
while running:
    clock.tick(FPS)
    screen.fill(WHITE)

    # --- Events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    dx = 0

    if keys[pygame.K_LEFT]:
        dx = -player_vel_x
    if keys[pygame.K_RIGHT]:
        dx = player_vel_x

    player.x += dx

    # --- Gravity ---
    player_vel_y += gravity
    player.y += player_vel_y

    on_ground = False
    touch_left = False
    touch_right = False

    # --- Platform collision ---
    for plat in platforms:
        if player.colliderect(plat):
            if player_vel_y > 0:
                player.bottom = plat.top
                player_vel_y = 0
                on_ground = True
            elif player_vel_y < 0:
                player.top = plat.bottom
                player_vel_y = 0

    # --- Moving platforms ---
    for m in moving_platforms:
        m["rect"].x += m["dir"] * 2
        if m["rect"].x < 1000 or m["rect"].x > 1500:
            m["dir"] *= -1

        if player.colliderect(m["rect"]) and player_vel_y > 0:
            player.bottom = m["rect"].top
            player_vel_y = 0
            on_ground = True

    # --- Wall detection ---
    for plat in platforms:
        if player.colliderect(plat):
            if dx > 0:
                player.right = plat.left
                touch_right = True
            elif dx < 0:
                player.left = plat.right
                touch_left = True

    # --- Jumping ---
    if keys[pygame.K_SPACE]:
        if on_ground:
            player_vel_y = jump_strength
        elif touch_left:
            player_vel_y = wall_jump_y
            player.x += wall_jump_x
        elif touch_right:
            player_vel_y = wall_jump_y
            player.x -= wall_jump_x

    # --- Lava death ---
    for l in lava:
        if player.colliderect(l):
            load_level(current_level)

    # --- Camera ---
    camera_x = player.x - WIDTH // 3

    # --- Level complete ---
    if player.x > levels[current_level]["end_x"]:
        current_level += 1
        if current_level >= len(levels):
            print("YOU WIN!")
            running = False
        else:
            load_level(current_level)
            player_vel_x += 1  # difficulty increase

    # --- Draw ---
    for plat in platforms:
        pygame.draw.rect(screen, GREEN,
            pygame.Rect(plat.x - camera_x, plat.y, plat.width, plat.height))

    for m in moving_platforms:
        pygame.draw.rect(screen, GRAY,
            pygame.Rect(m["rect"].x - camera_x, m["rect"].y,
                        m["rect"].width, m["rect"].height))

    for l in lava:
        pygame.draw.rect(screen, RED,
            pygame.Rect(l.x - camera_x, l.y, l.width, l.height))

    pygame.draw.rect(screen, BLUE,
        pygame.Rect(player.x - camera_x, player.y, player.width, player.height))

    level_text = font.render(f"Level {current_level + 1}", True, GRAY)
    screen.blit(level_text, (20, 20))

    pygame.display.flip()

pygame.quit()
sys.exit()
