import pygame
import os
import random

# Initialize Pygame & Mixer Engine
pygame.init()
pygame.mixer.init()

# Setup Screen Dimensions
WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_dialog((WIDTH, HEIGHT)) if hasattr(pygame, 'set_dialog') else pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Collector Simulator")

# Colors
BG_COLOR = (30, 30, 30)
PLAYER_COLOR = (0, 122, 204)
COIN_COLOR = (234, 179, 8)

# Load SFX safely using os.path
AUDIO_DIR = os.path.join(os.path.dirname(__file__), "assets")
COIN_SFX_PATH = os.path.join(AUDIO_DIR, "coin.wav")

try:
    coin_sound = pygame.mixer.Sound(COIN_SFX_PATH)
except Exception as e:
    print(f"Warning: Could not load sound file: {e}")
    coin_sound = None

# Game Objects
player = pygame.Rect(300, 220, 32, 32)
coin = pygame.Rect(100, 100, 20, 20)
score = 0
clock = pygame.time.Clock()
SPEED = 5

running = True
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Key State Handling
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]: player.x -= SPEED
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]: player.x += SPEED
    if keys[pygame.K_UP] or keys[pygame.K_w]: player.y -= SPEED
    if keys[pygame.K_DOWN] or keys[pygame.K_s]: player.y += SPEED

    # Clamp Player to Screen
    player.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

    # Collision Detection
    if player.colliderect(coin):
        score += 10
        if coin_sound:
            coin_sound.play()
        # Relocate Coin
        coin.x = random.randint(20, WIDTH - 40)
        coin.y = random.randint(20, HEIGHT - 40)

    # Drawing
    screen.fill(BG_COLOR)
    pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=6)
    pygame.draw.ellipse(screen, COIN_COLOR, coin)
    pygame.display.flip()

pygame.quit()