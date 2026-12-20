import pygame
import sys
import random

pygame.init()

# ------------------ SCREEN ------------------
WIDTH, HEIGHT = 900, 450
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Geometry Dash - 999 Levels")

clock = pygame.time.Clock()
FPS = 60
font = pygame.font.SysFont(None, 48)
small_font = pygame.font.SysFont(None, 28)

# ------------------ COLORS ------------------
WHITE = (255,255,255)
BLACK = (0,0,0)
BLUE = (0,140,255)
RED = (255,60,60)
GREEN = (0,200,0)
YELLOW = (255,220,0)
PURPLE = (160,80,255)
GRAY = (80,80,80)

# ------------------ PLAYER ------------------
player = pygame.Rect(120, HEIGHT - 110, 40, 40)
vel_y = 0
gravity = 0.9
jump_power = -14
gravity_dir = 1
on_ground = False
speed = 6
camera_x = 0

ground = pygame.Rect(0, HEIGHT - 70, 10000, 70)
ceiling = pygame.Rect(0, 0, 10000, 40)

# ------------------ LEVEL GENERATION ------------------
def generate_level(level_num):
    length = 1800 + level_num * 15
    platforms = []
    spikes = []
    pads = []
    orbs = []
    portals = []

    x = 500
    gap = max(220 - level_num // 5, 120)

    for i in range(25 + level_num // 3):
        r = random.random()

        if r < 0.4:
            spikes.append(pygame.Rect(x, HEIGHT-100, 40, 30))
        elif r < 0.6:
            platforms.append(pygame.Rect(x, random.choice([220,260,300]), 120, 20))
        elif r < 0.75:
            pads.append(pygame.Rect(x, HEIGHT-90, 40, 20))
        elif r < 0.9:
            orbs.append(pygame.Rect(x, random.choice([230,260]), 20, 20))
        else:
            portals.append(pygame.Rect(x, HEIGHT-130, 30, 60))

        x += gap

    return {
        "length": length,
        "platforms": platforms,
        "spikes": spikes,
        "pads": pads,
        "orbs": orbs,
        "portals": portals
    }

# Pre-generate 999 levels
levels = [generate_level(i+1) for i in range(999)]

# ------------------ FUNCTIONS ------------------
def reset_player():
    global vel_y, gravity_dir, camera_x
    player.x, player.y = 120, HEIGHT - 110
    vel_y = 0
    gravity_dir = 1
    camera_x = 0

# ------------------ GAME STATE ------------------
state = "menu"
current_level = 0

# ------------------ MAIN LOOP ------------------
running = True
while running:
    clock.tick(FPS)
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if state == "menu" and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                current_level = 0
                reset_player()
                state = "game"

        if state == "game" and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if on_ground:
                    vel_y = jump_power * gravity_dir
                else:
                    for orb in levels[current_level]["orbs"]:
                        if player.colliderect(orb):
                            vel_y = jump_power * gravity_dir * 1.2

    # ------------------ MENU ------------------
    if state == "menu":
        title = font.render("GEOMETRY DASH", True, BLUE)
        screen.blit(title, (WIDTH//2 - 220, 120))

        info = small_font.render("Press ENTER to start (999 Levels)", True, BLACK)
        screen.blit(info, (WIDTH//2 - 190, 200))

    # ------------------ GAME ------------------
    if state == "game":
        level = levels[current_level]

        player.x += speed + current_level * 0.02

        vel_y += gravity * gravity_dir
        player.y += vel_y
        on_ground = False

        if gravity_dir == 1 and player.colliderect(ground):
            player.bottom = ground.top
            vel_y = 0
            on_ground = True

        if gravity_dir == -1 and player.colliderect(ceiling):
            player.top = ceiling.bottom
            vel_y = 0
            on_ground = True

        for p in level["platforms"]:
            if player.colliderect(p):
                if gravity_dir == 1 and vel_y > 0:
                    player.bottom = p.top
                    vel_y = 0
                    on_ground = True
                elif gravity_dir == -1 and vel_y < 0:
                    player.top = p.bottom
                    vel_y = 0
                    on_ground = True

        for pad in level["pads"]:
            if player.colliderect(pad):
                vel_y = jump_power * gravity_dir * 1.5

        for portal in level["portals"]:
            if player.colliderect(portal):
                gravity_dir *= -1
                vel_y = 0

        for spike in level["spikes"]:
            if player.colliderect(spike):
                reset_player()

        if player.top > HEIGHT or player.bottom < 0:
            reset_player()

        camera_x = player.x - 200

        pygame.draw.rect(screen, GRAY, (ground.x-camera_x, ground.y, ground.width, ground.height))
        pygame.draw.rect(screen, GRAY, (ceiling.x-camera_x, ceiling.y, ceiling.width, ceiling.height))

        for p in level["platforms"]:
            pygame.draw.rect(screen, GREEN, (p.x-camera_x,p.y,p.width,p.height))

        for s in level["spikes"]:
            pygame.draw.polygon(screen, RED, [
                (s.x-camera_x, s.y+s.height),
                (s.x+s.width//2-camera_x, s.y),
                (s.x+s.width-camera_x, s.y+s.height)
            ])

        for pad in level["pads"]:
            pygame.draw.rect(screen, YELLOW, (pad.x-camera_x,pad.y,pad.width,pad.height))

        for orb in level["orbs"]:
            pygame.draw.circle(screen, PURPLE, (orb.centerx-camera_x,orb.centery),10)

        for portal in level["portals"]:
            pygame.draw.rect(screen, PURPLE, (portal.x-camera_x,portal.y,portal.width,portal.height),3)

        pygame.draw.rect(screen, BLUE, (player.x-camera_x,player.y,player.width,player.height))

        progress = min(player.x / level["length"], 1)
        pygame.draw.rect(screen, BLACK, (200, 20, 500, 10), 2)
        pygame.draw.rect(screen, BLUE, (200, 20, 500 * progress, 10))

        lvl_text = small_font.render(f"Level {current_level+1} / 999", True, BLACK)
        screen.blit(lvl_text, (20, 20))

        if player.x > level["length"]:
            current_level += 1
            if current_level >= 999:
                state = "menu"
            reset_player()

    pygame.display.flip()

pygame.quit()
sys.exit()
