import sys
import random
import pygame

# 1. Initialize Pygame & Audio Mixer
pygame.init()
pygame.mixer.init()

# Screen Dimensions & Settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame Audio Demo - Coin Collector")
clock = pygame.time.Clock()

# Colors (RGB)
BG_COLOR = (30, 30, 40)
PLAYER_COLOR = (70, 130, 180)
COIN_COLOR = (255, 215, 0)
WHITE = (255, 255, 255)
TEXT_COLOR = (200, 200, 200)

# Player Setup
player_size = 40
player_x = WIDTH // 2
player_y = HEIGHT // 2
player_speed = 6

# Coin Setup
coin_size = 25
coin_x = random.randint(50, WIDTH - 50)
coin_y = random.randint(50, HEIGHT - 50)
score = 0

# Font Setup
font = pygame.font.SysFont("Arial", 26)

# 2. Load Music and Sound Effects
import os

# Get the folder where main.py is currently saved
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Build safe absolute paths
music_path = os.path.join(BASE_DIR, "sounds", "funk_police-electrofunktherapy_-_balanced-high.wav")
sound_path = os.path.join(BASE_DIR, "sounds", "coin_collect.wav")

# 2. Load Music and Sound Effects
try:
    pygame.mixer.music.load(music_path)
    pygame.mixer.music.set_volume(0.4)
    pygame.mixer.music.play(-1)
except pygame.error as e:
    print(f"Warning: Could not load background music. Error: {e}")

try:
    collect_sound = pygame.mixer.Sound(sound_path)
    collect_sound.set_volume(0.8)
except pygame.error as e:
    print(f"Warning: Could not load sound effect. Error: {e}")
    collect_sound = None
# ------------------------------------
# Main Game Loop
# ------------------------------------
running = True
while running:
    # Event Handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        # Press SPACE to Pause/Unpause Music
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if pygame.mixer.music.get_busy():
                    pygame.mixer.music.pause()
                else:
                    pygame.mixer.music.unpause()

    # Movement Controls (Arrow Keys or WASD)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_x += player_speed
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        player_y -= player_speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        player_y += player_speed

    # Keep Player Inside Screen Boundaries
    player_x = max(0, min(WIDTH - player_size, player_x))
    player_y = max(0, min(HEIGHT - player_size, player_y))

    # Define Collision Rectangles
    player_rect = pygame.Rect(player_x, player_y, player_size, player_size)
    coin_rect = pygame.Rect(coin_x, coin_y, coin_size, coin_size)

    # Check Collision between Player and Coin
    if player_rect.colliderect(coin_rect):
        score += 1
        if collect_sound:
            collect_sound.play()  # Play sound effect
        
        # Respawn Coin at a random new location
        coin_x = random.randint(30, WIDTH - 50)
        coin_y = random.randint(30, HEIGHT - 50)

    # Drawing / Rendering
    screen.fill(BG_COLOR)
    
    # Draw Player and Coin
    pygame.draw.rect(screen, PLAYER_COLOR, player_rect)
    pygame.draw.ellipse(screen, COIN_COLOR, coin_rect)

    # Render UI Text (Score & Controls)
    score_text = font.render(f"Score: {score}", True, WHITE)
    controls_text = font.render("Move: Arrows/WASD | Toggle Music: SPACE", True, TEXT_COLOR)
    
    screen.blit(score_text, (20, 20))
    screen.blit(controls_text, (20, HEIGHT - 40))

    # Update Display & Cap Framerate to 60 FPS
    pygame.display.flip()
    clock.tick(60)

# Clean Exit
pygame.quit()
sys.exit()